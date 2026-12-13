# M17 · Large domain · regional mean loss

[Study index](../../../README.md) · [Methods and limitations](../../../docs/method.md) · [All configurations](../../../results/matrix.csv)

## Why this case was run

Normalize residual contributions across regions and track gradients. At the common 50,000-step comparison, the mean diagnostic near-field speed component falls to 0.14030 and flux imbalance rises to 3.9544%. Small lift coexists with negative drag. Local residual reduction alone misses this failure.

Comparison case · [M16 — Large domain · scaled turbulence](../../../models/TMR/M16/README.md)

## Implementation matrix

| Setting | M16 | M17 |
|---|---|---|
| Re (source setting) | 6,000,000 | 6,000,000 |
| Equations | Steady RANS, k–ε | Steady RANS, k–ε |
| Wall treatment | High-Re k–ε, physical no-slip | High-Re k–ε, physical no-slip |
| Geometry | TMR polygon | TMR polygon |
| Architecture in source | 4 × fully_connected | 4 × fully_connected |
| Optimizer | adam | adam |
| Initial learning rate | 1e-4 | 1e-4 |
| Scheduler | tf_exponential_lr | tf_exponential_lr |
| Loss | custom-aggregator | custom-aggregator |
| Training limit in base YAML | 1000000 | 1000000 |
| Near / far batch | 7000 / 6000 | 7000 / 6000 |
| Field evidence | Step 50000 | Step 50000 |
| custom.gradient_batch_size | — | 128 |
| custom.gradient_diagnostics_enabled | — | true |
| custom.gradient_diagnostics_interval | — | 1000 |
| custom.normalize_interior_by_area | — | true |
| custom.pde_ep_ref_factor | — | 1.0 |
| custom.pde_k_ref_factor | — | 1.0 |
| custom.pde_reference_mode | — | "freestream" |
| network_dir | "network_checkpoint_ke_20c_v2_graded" | "network_checkpoint_ke_20c_v3_graded" |

<details>
<summary>File-by-file differences</summary>

| Path relative to src | Change |
|---|---|
| adaptive_sampling.py | identical |
| airfoil_ke_corrected.py | modified |
| cloud_io.py | identical |
| conf/config.yaml | modified |
| conf/loss/custom-aggregator.yaml | identical |
| custom_aggregator.py | identical |
| custom_airfoil_geometry.py | identical |
| custom_k_ep_corrected.py | identical |
| diagnostics.py | identical |
| dynamic_sampling.py | identical |
| export_results.py | identical |
| graded_sampling.py | identical |
| gradient_diagnostics.py | added |
| normalization.py | added |
| preflight_geometry.py | identical |
| preview_sampling.py | modified |
| region_loss.py | added |
| sampling_solver.py | modified |
| test_adaptive_sampling.py | identical |
| test_graded_sampling.py | identical |
| test_v2.py | identical |
| test_v3.py | added |
| turbulence_scaling.py | identical |

</details>

[Line-by-line changes to common files](changes.diff)

The comparison follows a research question. The source and base YAML describe the available implementation. Hydra overrides, restarts and the exact code used to write an unversioned field can differ.

## What the archive shows

| Step | CD,p | CD,v | CD | CL | Cp RMSE | Cf RMSE | Median Cf ratio |
|---|---|---|---|---|---|---|---|
| 50000 | -4.03392e-05 | 6.37752e-08 | -4.02754e-05 | 2.85747e-05 | 0.201991 | 0.00361501 | 9.06793e-06 |

Using the native quadrature on this export gives CD = -7.3564e-06. Taking every second and every fourth surface point in the closed polygon gives -4.0274e-05 and -4.02689e-05. This spread measures extraction sensitivity at fixed network weights.

The mean streamwise component changes from 0.546143 U∞ in the far sample to 0.00506646 U∞ in the near sample. Near-field transverse RMS is 0.00129581 U∞. The near-sample mean k is 7.22274e-11 and mean ε is 1.89268e-11 in chord-based units. These are point statistics. A different sampling density changes their interpretation.

### Interpretation

Relative to M16, pressure RMSE improves from 0.21655 to 0.20199 while mass imbalance increases more than thirtyfold. The small negative pressure drag overwhelms the even smaller viscous term. Small lift in this state is consistent with a weak near-field flow.

### Near and far fields

![M17 velocity, pressure and available turbulence variables](fields.png)

Each panel uses the first and 99th percentiles of its own points. Color saturation preserves spatial detail. Use the table for magnitudes and the CSV for full extrema. White gaps indicate unsampled space.

| Field | Near mean | Near RMS | Far mean | Far RMS | Invalid values |
|---|---|---|---|---|---|
| u | 0.00506646 | 0.0272497 | 0.546143 | 0.66087 | 0 |
| v | -1.99103e-05 | 0.00129581 | -0.000880274 | 0.0205854 | 0 |
| p | -0.033319 | 0.0333192 | -0.00566251 | 0.0174076 | 0 |
| k | 7.22274e-11 | 7.00839e-10 | 3.0382e-07 | 4.84373e-07 | 0 |
| ep | 1.89268e-11 | 1.99706e-10 | 1.75976e-08 | 2.90178e-08 | 0 |

[Training log samples](loss.csv) · 491 entries across 1 log files. The highest recorded step is 50000 with loss 0.001894. Resets and duplicate log lines are retained. The loss scales depend on the objective.

## Surface and force comparisons

![Surface diagnostic for M17](surface.png)

[Surface samples](surface.csv) · Cp uses the archived upstream pressure datum. Cf uses the tangential projection of the molecular stress from automatic derivatives.

![Total drag and lift for the TMR cases](../../../figures/tmr.png)

![Pressure and skin friction against CFL3D–SA](../../../figures/tmr_profiles.png)

The dashed drag reference is 0.00819. CFL3D–SA is a low-Mach numerical comparator at Re = 6 million. M12 uses 500,000 steps, M16 and M17 use 50,000, and M15 is shown at initialization. Only M16 and M17 share the displayed nonzero budget.

## Source and reproducibility

[Solver](src/airfoil_ke_corrected.py) · [Base configuration](src/conf/config.yaml) · [Field statistics](field_statistics.csv) · [Evidence and SHA-256](evidence.csv) · [Result record](result.json)

Archive directory `giannakos/PINNs-for-turbulent-aerodynamics/k_e_noslip_20c_v3`. Selected near sample `outputs/ke_20c_v3_control/network_checkpoint_ke_20c_v3_graded/training_history/step_0050000/inferencers/near_field_1.vtp`.

From this case’s `src/` directory, the historical entry point is `python airfoil_ke_corrected.py`. Review the [runtime requirements](../../../docs/method.md) before launching. The saved results can be inspected without running the solver.

## Relevant literature

- [Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations](https://doi.org/10.1016/j.jcp.2018.10.045)
- [Pinned PhysicsNeMo Sym airfoil example, commit 0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c](https://github.com/NVIDIA/physicsnemo-sym/tree/0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c/examples/airfoil_pinn)
- [The numerical computation of turbulent flows](https://doi.org/10.1016/0045-7825(74)90029-2)
- [Physics-informed neural networks for solving Reynolds-averaged Navier–Stokes equations](https://doi.org/10.1063/5.0095270)
- [Understanding and Mitigating Gradient Flow Pathologies in Physics-Informed Neural Networks](https://doi.org/10.1137/20M1318043)
- [2D NACA 0012 Airfoil Validation Case](https://tmbwg.github.io/turbmodels/naca0012_val.html)
- [2D NACA 0012 Airfoil Validation — SA Model Results](https://tmbwg.github.io/turbmodels/naca0012_val_sa.html)
