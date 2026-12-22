# M12D · NACA 0012 at 0°, Re = 6,000,000

This experiment retains [M12C](../M12C/README.md) geometry, SDF weighting, 7,000 near-field and 6,000 far-field samples, seed 1701 and resampling every 1,000 steps. The inlet and top/bottom use relative residuals (q − q∞)/q∞ for k and ε. The outlet prescribes only p = 0. No-slip and the k = 0 wall target are unchanged.

## Run

In the same single-GPU PhysicsNeMo Sym environment as M12C, start a fresh run. The raw output mapping has changed, so keep M12C checkpoints separate.

```bash
git clone --branch main --depth 1 --filter=blob:none --sparse https://github.com/georgios-giannakos/Thesis_PINNs.git M12D_run
cd M12D_run
git sparse-checkout set models/TMR/M12D
cd models/TMR/M12D
python src/test_m12d.py
bash train.sh training.max_steps=200000
```

The example overrides the inherited 1,000,000-step limit. The wrapper archives results every 10,000 steps. Rerun in the same directory with the same settings to resume. The default checkpoint directory is `network_checkpoint_M12D`.

## Positive turbulence fields

For each field q, the network returns a raw z. With floor f = 1e-12 and scales sₖ = 1e-3 and sε = 1e-2, the transform is

```text
shift = inverse_softplus((q∞ - f) / s)
q = f + s * softplus(z + shift)
```

The shift is computed from each prescribed freestream value. At z = 0 the result is q∞. At large positive z the slope approaches s. The output scale is independent of the unchanged PDE normalization. A later sensitivity run can use `custom.ep_output_scale=0.1 network_dir=network_checkpoint_M12D_ep01`.

## Adaptive PDE weights

[Wang, Sankaran, Wang and Perdikaris, An Expert’s Guide to Training Physics-informed Neural Networks](https://arxiv.org/pdf/2308.08468), equations 2.12–2.15 and section 5.2, motivate periodic L2 gradient norms and moving averages. M12D uses a custom per-network BC reference and cross-network limit. The numerical settings below are experimental choices.

At each update, four reverse passes measure all trainable parameters of the k and ε networks on the current batch. Rows i denote networks and columns j denote PDE losses. The measurements include the existing spatial weights and precede the adaptive multipliers.

```text
B_i = ||grad_theta_i L_i,relative_BC||₂
G_ij = ||grad_theta_i L_j,PDE||₂
target_j = clip(min over i with G_ij > 0 of B_i / G_ij, 1, 50)
lambda_j = 0.95 * lambda_j + 0.05 * target_j
```

A zero diagonal norm keeps the previous weight. Only k_equation and ep_equation receive these multipliers. The minimum limits the target when a PDE strongly affects the other network. The floor and averaging mean this is no strict bound on the applied gradients. The PDE gradient cosines diagnose conflicts. Adam still uses its own moment estimates.

| Setting | Rationale |
| --- | --- |
| First update at 25,000 | First 500-step tick where the original tanh initialization weight is below 1% (0.669%). |
| Interval 500 | Two observations per 1,000-step resampling period. The guide discusses intervals of 100 or 1,000 steps. |
| EMA decay 0.95 | Half-life of ln(0.5)/ln(0.95) ≈ 13.51 updates or 6,757 steps. |
| Initial and minimum 1 | Preserve the baseline PDE contribution as a lower bound. |
| Maximum 50 | About 1.6 times the larger direct M12C ratio. The first update from 1 can reach at most 3.45. |

Replaying the M12C step 84,000 gradient report gives direct BC/PDE ratios of 6.12 and 31.15. The ε PDE also acts on the k network, where 7.57623e-6 / 9.71192e-7 ≈ 7.80. Thus the two targets would be 6.12 and 7.80, giving weights 1.256 and 1.340 from an initial pair of ones. These are diagnostic calculations from M12C. M12D recomputes them during training.

## Diagnostics

Each update appends a row to `gradient_balance.jsonl` in the checkpoint directory. Fields are step, bc, pde, cosine, target and weights in k, ε order. Both weights and the last update step are checkpointed. Compare wake velocity deficits, k, ε and local residuals at matched downstream stations against M12C. A higher weight alone does not establish wake recovery.
