# M15 · Large domain · adaptive sampling

[Study index](../../../README.md) · [Methods and limitations](../../../docs/method.md) · [All configurations](../../../results/matrix.csv)

## Why this case was run

Expand the far boundary and grade the sampling cells. The recorded configuration enables residual adaptation. The only step-bound field is initialization, while the optimizer reached 11,000. The field below can diagnose initialization only.

Comparison case · [M12 — Sharp trailing edge · compact domain](../../../models/TMR/M12/README.md)

## Implementation matrix

| Setting | M12 | M15 |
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
| Field evidence | Step 500000 | Step 0 |
| custom.farfield_chords | — | 20.0 |
| custom.inference_batch_size | — | 1024 |
| custom.rad_candidate_points | — | 229000 |
| custom.rad_enabled | — | true |
| custom.rad_exponent | — | 1.0 |
| custom.rad_floor | — | 1.0 |
| custom.rad_pde_budget | — | 14000 |
| custom.rad_score_batch_size | — | 512 |
| custom.rad_start_step | — | 30000 |
| custom.rad_total_budget | — | 0 |
| custom.sampling_growth_ratio | — | 1.15 |
| custom.sampling_target_y_plus | — | 0.5 |
| network_dir | "network_checkpoint_ke_noslip" | "network_checkpoint_ke_noslip_20c_lambda1_rad" |

<details>
<summary>File-by-file differences</summary>

| Path relative to src | Change |
|---|---|
| adaptive_sampling.py | added |
| airfoil_ke_corrected.py | modified |
| conf/config.yaml | modified |
| conf/loss/custom-aggregator.yaml | identical |
| custom_aggregator.py | identical |
| custom_airfoil_geometry.py | identical |
| custom_k_ep_corrected.py | identical |
| dynamic_sampling.py | identical |
| export_results.py | added |
| graded_sampling.py | added |
| preflight_geometry.py | identical |
| preview_sampling.py | added |
| sampling_solver.py | modified |
| test_adaptive_sampling.py | added |
| test_graded_sampling.py | added |

</details>

[Line-by-line changes to common files](changes.diff)

The comparison follows a research question. The source and base YAML describe the available implementation. Hydra overrides, restarts and the exact code used to write an unversioned field can differ.

## What the archive shows

| Step | CD,p | CD,v | CD | CL | Cp RMSE | Cf RMSE | Median Cf ratio |
|---|---|---|---|---|---|---|---|
| 0 | 0.000592455 | 3.26581e-10 | 0.000592455 | -0.00183384 | 0.57116 | 0.00361504 | 1.3858e-07 |

Using the native quadrature on this export gives CD = 0.000439627. Taking every second and every fourth surface point in the closed polygon gives 0.000592412 and 0.000592248. This spread measures extraction sensitivity at fixed network weights.

The mean streamwise component changes from 0.24767 U∞ in the far sample to 0.00491288 U∞ in the near sample. Near-field transverse RMS is 0.00296781 U∞. The near-sample mean k is 1.49781e-06 and mean ε is 1.22031e-07 in chord-based units. These are point statistics. A different sampling density changes their interpretation.

### Interpretation

This snapshot establishes the initial scales for the enlarged domain. Its pressure RMSE is about 0.57 and its wall shear is negligible. Comparing this initial field directly with a trained compact-domain solution would confound optimization progress with domain size.

### Near and far fields

![M15 velocity, pressure and available turbulence variables](fields.png)

Each panel uses the first and 99th percentiles of its own points. Color saturation preserves spatial detail. Use the table for magnitudes and the CSV for full extrema. White gaps indicate unsampled space.

| Field | Near mean | Near RMS | Far mean | Far RMS | Invalid values |
|---|---|---|---|---|---|
| u | 0.00491288 | 0.00491864 | 0.24767 | 0.463291 | 0 |
| v | -0.00164419 | 0.00296781 | -0.00146531 | 0.160949 | 0 |
| p | -0.0047512 | 0.00503968 | -0.102993 | 0.269164 | 0 |
| k | 1.49781e-06 | 1.49781e-06 | 1.74906e-06 | 1.81015e-06 | 0 |
| ep | 1.22031e-07 | 1.22032e-07 | 9.74341e-08 | 1.02166e-07 | 0 |

[Training log samples](loss.csv) · 116 entries across 1 log files. The highest recorded step is 11500 with loss 0.005042. Resets and duplicate log lines are retained. The loss scales depend on the objective.

## Surface and force comparisons

![Surface diagnostic for M15](surface.png)

[Surface samples](surface.csv) · Cp uses the archived upstream pressure datum. Cf uses the tangential projection of the molecular stress from automatic derivatives.

![Total drag and lift for the TMR cases](../../../figures/tmr.png)

![Pressure and skin friction against CFL3D–SA](../../../figures/tmr_profiles.png)

The dashed drag reference is 0.00819. CFL3D–SA is a low-Mach numerical comparator at Re = 6 million. M12 uses 500,000 steps, M16 and M17 use 50,000, and M15 is shown at initialization. Only M16 and M17 share the displayed nonzero budget.

## Source and reproducibility

[Solver](src/airfoil_ke_corrected.py) · [Base configuration](src/conf/config.yaml) · [Field statistics](field_statistics.csv) · [Evidence and SHA-256](evidence.csv) · [Result record](result.json)

Archive directory `giannakos/PINNs-for-turbulent-aerodynamics/PINNs-for-turbulent-aerodynamics/k_e_noslip_20c`. Selected near sample `outputs/airfoil_ke_corrected/network_checkpoint_ke_noslip_20c_lambda1_rad/training_history/step_0000000/inferencers/near_field_1.vtp`.

From this case’s `src/` directory, the historical entry point is `python airfoil_ke_corrected.py`. Review the [runtime requirements](../../../docs/method.md) before launching. The saved results can be inspected without running the solver.

## Relevant literature

- [Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations](https://doi.org/10.1016/j.jcp.2018.10.045)
- [Pinned PhysicsNeMo Sym airfoil example, commit 0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c](https://github.com/NVIDIA/physicsnemo-sym/tree/0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c/examples/airfoil_pinn)
- [The numerical computation of turbulent flows](https://doi.org/10.1016/0045-7825(74)90029-2)
- [Physics-informed neural networks for solving Reynolds-averaged Navier–Stokes equations](https://doi.org/10.1063/5.0095270)
- [A comprehensive study of non-adaptive and residual-based adaptive sampling for physics-informed neural networks](https://arxiv.org/abs/2207.10289)
- [2D NACA 0012 Airfoil Validation Case](https://tmbwg.github.io/turbmodels/naca0012_val.html)
- [2D NACA 0012 Airfoil Validation — SA Model Results](https://tmbwg.github.io/turbmodels/naca0012_val_sa.html)
