# SPDX-License-Identifier: Apache-2.0
"""CPU checks for the two M12D changes. Run with python test_m12d.py."""
import json
import math
from pathlib import Path
import tempfile
import unittest

import torch
from torch import nn
from omegaconf import OmegaConf

from custom_aggregator import CustomSum, targets
from turbulence_scaling import PositiveTurbulenceFields


CFG = OmegaConf.load(Path(__file__).parent / "conf/config.yaml").custom


class M12DTests(unittest.TestCase):
    def test_transform(self):
        for k, ep in [(1.5e-6, 1.215e-7), (0.004, 0.06)]:
            model = PositiveTurbulenceFields(
                k, ep, k_scale=CFG.k_output_scale, ep_scale=CFG.ep_output_scale,
                floor=CFG.positivity_floor)
            z = torch.tensor([-50., 0., 12., 60.], dtype=torch.float64, requires_grad=True)
            out = model({"k_star": z, "ep_star": z})
            for name, value in [("k", k), ("ep", ep)]:
                y = out[name]
                self.assertAlmostEqual(y[1].item(), value, delta=value*1e-10)
                self.assertTrue((y > 0).all())
                dy = torch.autograd.grad(y.sum(), z, create_graph=True)[0]
                ddy = torch.autograd.grad(dy.sum(), z)[0]
                self.assertTrue((dy > 0).all() and torch.isfinite(ddy).all())
            self.assertGreater(out["k"][2].item(), 0.005)
            self.assertGreater(out["ep"][3].item(), 0.45)

    def test_reference_and_limits(self):
        # Reconstructed M12C step 84000, rows = parameter groups, columns = PDEs.
        result = targets([7.57623e-6, 2.60634e-6],
                         [[1.23753e-6, 9.71192e-7], [3.75302e-7, 8.36657e-8]],
                         [1, 1], 1, 50)
        self.assertAlmostEqual(result[0], 6.12, places=2)
        self.assertAlmostEqual(result[1], 7.80, places=2)
        self.assertEqual(targets([100, 0], [[1, 0], [0, 1]], [1, 1], 1, 50), [50, 1])
        self.assertEqual(targets([4, 5], [[0, 0], [1, 0]], [2, 3], 1, 50), [2, 3])

    def test_full_gradients_transition_and_restart(self):
        k, ep = [nn.Linear(1, 1, dtype=torch.float64) for _ in range(2)]
        pars = tuple(k.parameters()) + tuple(ep.parameters())
        with tempfile.TemporaryDirectory() as folder:
            def build(state=None):
                agg = CustomSum(reversed(pars), 7)
                if state is not None:
                    agg.load_state_dict(state)
                agg.bind(k, ep, CFG, folder)
                self.assertFalse(list(agg.parameters()))
                return agg

            agg = build()
            # Both bias and weight participate. The two PDEs oppose each other on k.
            x = torch.ones(1, 1, dtype=torch.float64)
            a, b = k(x).sum(), ep(x).sum()
            losses = dict(k_bc_rel=8*a, ep_bc_rel=6*b, k_equation=2*a+b,
                          ep_equation=-4*a+b, u_init=3*a, u=2*b, k=a)
            for n in (0, 20000, 24999):
                decay = (torch.tanh(torch.tensor((20000-n)*0.0005))+1)*0.5
                expected = decay*losses["u_init"] + (1-decay)*sum(
                    v for t, v in losses.items() if t != "u_init")
                torch.testing.assert_close(agg(losses, torch.tensor(n)), expected)
            self.assertEqual(agg.previous_step, -1)
            loss = agg(losses, torch.tensor(25000))
            self.assertTrue(all(p.grad is None for p in pars))
            torch.testing.assert_close(agg.lambdas, a.new_tensor([1.15, 1.05]))
            first = json.loads((Path(folder) / "gradient_balance.jsonl").read_text())
            self.assertAlmostEqual(first["bc"][0], 8*math.sqrt(2))
            self.assertAlmostEqual(first["cosine"][0], -1.)
            self.assertAlmostEqual(first["cosine"][1], 1.)
            loss.backward(retain_graph=True)
            decay = (torch.tanh(torch.tensor(-2.5))+1)*0.5
            for p in k.parameters():
                expected = (1-decay)*(8+2*1.15-4*1.05+1) + decay*3
                self.assertAlmostEqual(p.grad.item(), expected.item(), places=5)
            restored = build(agg.state_dict())
            for n in (25000, 25499):
                restored(losses, n)
                torch.testing.assert_close(agg.lambdas, restored.lambdas)
            restored(losses, 25500)
            self.assertAlmostEqual(restored.lambdas[0].item(), 1.2925)
            self.assertEqual(len((Path(folder) / "gradient_balance.jsonl").read_text().splitlines()), 2)


if __name__ == "__main__":
    unittest.main()
