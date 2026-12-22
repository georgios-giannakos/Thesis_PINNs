# SPDX-FileCopyrightText: Copyright (c) 2023 - 2024 NVIDIA CORPORATION & AFFILIATES.
# SPDX-FileCopyrightText: All rights reserved.
# SPDX-License-Identifier: Apache-2.0
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""M12C initialization schedule and cross-checked k/epsilon PDE weights."""
import json
import math
from pathlib import Path

import torch
from torch import nn


def targets(bc, pde, old, lower, upper):
    """Rows are parameter groups, columns are unweighted PDE losses."""
    result = []
    for j in range(2):
        if pde[j][j] == 0:
            # There is no own-network gradient to amplify.
            result.append(old[j])
            continue
        limits = [bc[i] / pde[i][j] for i in range(2) if pde[i][j] > 0]
        result.append(max(lower, min(upper, *limits)))
    return result


def _norm(grads):
    return torch.linalg.vector_norm(torch.stack([torch.linalg.vector_norm(g) for g in grads]))


def _dot(left, right):
    return torch.stack([(a * b).sum() for a, b in zip(left, right)]).sum()


def measure(losses, groups):
    """Four reverse passes on the current batch, preserving the final Adam backward."""
    def gradients(key, params):
        return torch.autograd.grad(losses[key], params, retain_graph=True, create_graph=False)

    bc = [_norm(gradients(key, group))
          for key, group in zip(("k_bc_rel", "ep_bc_rel"), groups)]
    params = groups[0] + groups[1]
    k = gradients("k_equation", params)
    ep = gradients("ep_equation", params)
    split = len(groups[0])
    rows = []
    for s in (slice(None, split), slice(split, None)):
        rows.extend((_norm(k[s]), _norm(ep[s]), _dot(k[s], ep[s])))
    values = torch.stack(bc + rows).detach().cpu().tolist()
    if not all(math.isfinite(x) for x in values):
        raise FloatingPointError("Non-finite M12D gradient measurement")
    pde = [values[2:4], values[5:7]]
    cos = [max(-1., min(1., dot / (a * b))) if a and b else None
           for (a, b), dot in zip(pde, (values[4], values[7]))]
    return values[:2], pde, cos


class CustomSum(nn.Module):
    """PhysicsNeMo aggregator. Only the two weights and last update are checkpointed."""

    def __init__(self, params, num_losses, weights=None):
        super().__init__()
        params = tuple(params)
        self.param_ids = {id(p) for p in params}
        self.weights = weights or {}
        self.bound = False
        self.register_buffer("lambdas", params[0].new_ones(2))
        self.register_buffer("last_update", torch.tensor(-1, device=params[0].device))

    def bind(self, k_net, ep_net, cfg, directory):
        # Plain tuples avoid registering another copy of model parameters with Adam.
        self.groups = tuple(tuple(p for p in net.parameters() if p.requires_grad)
                            for net in (k_net, ep_net))
        ids = [{id(p) for p in group} for group in self.groups]
        if not all(ids) or ids[0] & ids[1] or not (ids[0] | ids[1]) <= self.param_ids:
            raise ValueError("Expected distinct k and epsilon networks in the optimizer")
        self.start, self.interval = int(cfg.gradient_start_step), int(cfg.gradient_update_interval)
        self.decay = float(cfg.gradient_ema_decay)
        self.lower, self.upper = float(cfg.lambda_min), float(cfg.lambda_max)
        initial = float(cfg.lambda_initial)
        if self.interval <= 0 or self.start < 0 or not 0 <= self.decay < 1:
            raise ValueError("Invalid gradient schedule")
        if not 0 < self.lower <= initial <= self.upper < math.inf:
            raise ValueError("Invalid M12D lambda bounds or initial value")
        self.log_path = Path(directory) / "gradient_balance.jsonl"
        self.log_path.parent.mkdir(parents=True, exist_ok=True)
        self.previous_step = int(self.last_update.item())
        if self.previous_step < 0:
            self.lambdas.fill_(initial)
        self.bound = True

    def update(self, losses, step):
        bc, pde, cos = measure(losses, self.groups)
        old = self.lambdas.tolist()
        goal = targets(bc, pde, old, self.lower, self.upper)
        # Detached statistics. No third derivatives through the weighting rule.
        self.lambdas.lerp_(self.lambdas.new_tensor(goal), 1 - self.decay)
        self.last_update.fill_(step)
        self.previous_step = step
        record = dict(step=step, bc=bc, pde=pde, cosine=cos,
                      target=goal, weights=self.lambdas.tolist())
        if not torch.distributed.is_initialized() or torch.distributed.get_rank() == 0:
            line = json.dumps(record, allow_nan=False)
            with self.log_path.open("a", encoding="utf-8") as file:
                file.write(line + "\n")
            print("[M12D] " + line, flush=True)

    def forward(self, losses, step):
        if not self.bound:
            raise RuntimeError("M12DSolver must bind turbulence networks before training")
        if self.weights:
            losses = {k: v * self.weights.get(k, 1.) for k, v in losses.items()}
        n = int(step)
        if (n >= self.start and (n - self.start) % self.interval == 0
                and n > self.previous_step and self.training and torch.is_grad_enabled()):
            self.update(losses, n)
        # Preserve the M12C tanh profile, including the small tail after the first update.
        step = torch.as_tensor(step, device=self.lambdas.device)
        decay = (torch.tanh((20000 - step.float()) * 0.0005) + 1.) * 0.5
        loss = torch.zeros_like(decay)
        for key, value in losses.items():
            if key == "k_equation":
                value = self.lambdas[0] * value
            elif key == "ep_equation":
                value = self.lambdas[1] * value
            loss = loss + (decay if "init" in key else 1 - decay) * value
        return loss
