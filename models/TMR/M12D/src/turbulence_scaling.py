# SPDX-License-Identifier: Apache-2.0
"""Positive turbulence fields anchored at the prescribed inlet state."""
import math

import torch.nn as nn
import torch.nn.functional as F


def inverse_softplus(x):
    # log(expm1(x)) without overflow at large x or cancellation near zero.
    return x + math.log(-math.expm1(-x))


class PositiveTurbulenceFields(nn.Module):
    def __init__(self, k_inlet, ep_inlet, *, k_scale, ep_scale, floor):
        super().__init__()
        if not all(math.isfinite(x) and x > 0 for x in
                   (k_inlet, ep_inlet, k_scale, ep_scale, floor)):
            raise ValueError("Turbulence scales, floor and inlet must be positive and finite")
        if floor >= min(k_inlet, ep_inlet):
            raise ValueError("Turbulence floor must be below both inlet values")
        self.floor = float(floor)
        self.k_scale = float(k_scale)
        self.ep_scale = float(ep_scale)
        self.k_shift = inverse_softplus((k_inlet - floor) / k_scale)
        self.ep_shift = inverse_softplus((ep_inlet - floor) / ep_scale)

    def forward(self, invar):
        return {
            "k": self.floor + self.k_scale * F.softplus(invar["k_star"] + self.k_shift),
            "ep": self.floor + self.ep_scale * F.softplus(invar["ep_star"] + self.ep_shift),
        }
