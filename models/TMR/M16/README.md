# M16 · Large domain · scaled turbulence

[Study index](../../../README.md) · [Methods and limitations](../../../docs/method.md) · [All configurations](../../../results/matrix.csv)

## Why this case was run

Disable residual adaptation in the archived launch and revise turbulence scaling. At 50,000 steps the diagnostic near-field mean u/U∞ is 0.80803. Relative net flux is 0.1208%, yet friction remains severely suppressed. The later 88,000-step checkpoint has a different evidence status.

Comparison case · [M15 — Large domain · adaptive sampling](../../../models/TMR/M15/README.md)

## Implementation matrix

| Setting | M15 | M16 |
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
| Field evidence | Step 0 | Step 50000 |
| custom.diagnostics_batch_size | — | 256 |
| custom.diagnostics_boundary_points | — | 512 |
| custom.diagnostics_enabled | — | true |
| custom.diagnostics_points_per_region | — | 2048 |
| custom.diagnostics_seed | — | 92821 |
| custom.ep_output_scale | — | 0.01 |
| custom.k_output_scale | — | 0.001 |
| custom.network_seed | — | 1701 |
| custom.rad_enabled | true | false |
| network_dir | "network_checkpoint_ke_noslip_20c_lambda1_rad" | "network_checkpoint_ke_20c_v2_graded" |
| save_filetypes | — | "vtk,np" |

<details>
<summary>File-by-file differences</summary>

| Path relative to src | Change |
|---|---|
| adaptive_sampling.py | identical |
| airfoil_ke_corrected.py | modified |
| cloud_io.py | added |
| conf/config.yaml | modified |
| conf/loss/custom-aggregator.yaml | identical |
| custom_aggregator.py | identical |
| custom_airfoil_geometry.py | identical |
| custom_k_ep_corrected.py | modified |
| diagnostics.py | added |
| dynamic_sampling.py | identical |
| export_results.py | identical |
| graded_sampling.py | identical |
| preflight_geometry.py | identical |
| preview_sampling.py | modified |
| sampling_solver.py | modified |
| test_adaptive_sampling.py | identical |
| test_graded_sampling.py | modified |
| test_v2.py | added |
| turbulence_scaling.py | added |

</details>

[Line-by-line changes to common files](changes.diff)

The comparison follows a research question. The source and base YAML describe the available implementation. Hydra overrides, restarts and the exact code used to write an unversioned field can differ.

## What the archive shows

| Step | CD,p | CD,v | CD | CL | Cp RMSE | Cf RMSE | Median Cf ratio |
|---|---|---|---|---|---|---|---|
| 50000 | 0.000593046 | 1.0619e-06 | 0.000594108 | -0.00061776 | 0.216552 | 0.00361445 | 7.97915e-05 |

Using the native quadrature on this export gives CD = 0.000617261. Taking every second and every fourth surface point in the closed polygon gives 0.000593927 and 0.000593276. This spread measures extraction sensitivity at fixed network weights.

The mean streamwise component changes from 0.801703 U∞ in the far sample to 0.0664827 U∞ in the near sample. Near-field transverse RMS is 0.00319948 U∞. The near-sample mean k is 1.11586e-10 and mean ε is 1.33814e-09 in chord-based units. These are point statistics. A different sampling density changes their interpretation.

### Interpretation

At 50,000 steps this case has lower mass imbalance than M17 and positive drag. Its median friction ratio still falls below 0.0001. The integrated balance can be fairly tight while the wall derivative remains much too small.

### Near and far fields

![M16 velocity, pressure and available turbulence variables](fields.png)

Each panel uses the first and 99th percentiles of its own points. Color saturation preserves spatial detail. Use the table for magnitudes and the CSV for full extrema. White gaps indicate unsampled space.

| Field | Near mean | Near RMS | Far mean | Far RMS | Invalid values |
|---|---|---|---|---|---|
| u | 0.0664827 | 0.206761 | 0.801703 | 0.878343 | 0 |
| v | 0.00104951 | 0.00319948 | -0.00151727 | 0.00744452 | 0 |
| p | -0.0184055 | 0.0185443 | 7.30079e-05 | 0.00693571 | 0 |
| k | 1.11586e-10 | 5.88302e-10 | 5.22916e-07 | 8.06651e-07 | 0 |
| ep | 1.33814e-09 | 3.22954e-09 | 2.97628e-08 | 5.45768e-08 | 0 |

[Training log samples](loss.csv) · 888 entries across 1 log files. The highest recorded step is 88700 with loss 0.0003493. Resets and duplicate log lines are retained. The loss scales depend on the objective.

## Surface and force comparisons

![Surface diagnostic for M16](surface.png)

[Surface samples](surface.csv) · Cp uses the archived upstream pressure datum. Cf uses the tangential projection of the molecular stress from automatic derivatives.

![Total drag and lift for the TMR cases](../../../figures/tmr.png)

![Pressure and skin friction against CFL3D–SA](../../../figures/tmr_profiles.png)

The dashed drag reference is 0.00819. CFL3D–SA is a low-Mach numerical comparator at Re = 6 million. M12 uses 500,000 steps, M16 and M17 use 50,000, and M15 is shown at initialization. Only M16 and M17 share the displayed nonzero budget.

## Source and reproducibility

[Solver](src/airfoil_ke_corrected.py) · [Base configuration](src/conf/config.yaml) · [Field statistics](field_statistics.csv) · [Evidence and SHA-256](evidence.csv) · [Result record](result.json)

Archive directory `giannakos/PINNs-for-turbulent-aerodynamics/k_e_noslip_20c_v2`. Selected near sample `outputs/custom.rad_enabled=false/airfoil_ke_corrected/network_checkpoint_ke_20c_v2_graded/training_history/step_0050000/inferencers/near_field_1.vtp`.

From this case’s `src/` directory, the historical entry point is `python airfoil_ke_corrected.py`. Review the [runtime requirements](../../../docs/method.md) before launching. The saved results can be inspected without running the solver.

## Relevant literature

- [Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations](https://doi.org/10.1016/j.jcp.2018.10.045)
- [Pinned PhysicsNeMo Sym airfoil example, commit 0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c](https://github.com/NVIDIA/physicsnemo-sym/tree/0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c/examples/airfoil_pinn)
- [The numerical computation of turbulent flows](https://doi.org/10.1016/0045-7825(74)90029-2)
- [Physics-informed neural networks for solving Reynolds-averaged Navier–Stokes equations](https://doi.org/10.1063/5.0095270)
- [A comprehensive study of non-adaptive and residual-based adaptive sampling for physics-informed neural networks](https://arxiv.org/abs/2207.10289)
- [2D NACA 0012 Airfoil Validation Case](https://tmbwg.github.io/turbmodels/naca0012_val.html)
- [2D NACA 0012 Airfoil Validation — SA Model Results](https://tmbwg.github.io/turbmodels/naca0012_val_sa.html)
