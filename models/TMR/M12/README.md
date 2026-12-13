# M12 · Sharp trailing edge · compact domain

[Study index](../../../README.md) · [Methods and limitations](../../../docs/method.md) · [All configurations](../../../results/matrix.csv)

## Why this case was run

Adopt a TMR-compatible closed polygon, arc-length sampling and exported velocity derivatives. At 500,000 steps pressure follows the numerical reference more closely than in the two large-domain 50,000-step fields. Median friction is only about 1.34% of the reference. The high-Re closure lacks a complete low-Re wall treatment.

Comparison case · [M03C — Corrected Ver1 · legacy geometry](../../../models/RANS/M03C/README.md)

## Implementation matrix

| Setting | M03C | M12 |
|---|---|---|
| Re (source setting) | 1,000,000 | 6,000,000 |
| Equations | Steady RANS, k–ε | Steady RANS, k–ε |
| Wall treatment | k–ε with physical wall constraints | High-Re k–ε, physical no-slip |
| Geometry | Legacy NACA implementation | TMR polygon |
| Architecture in source | 4 × fully_connected | 4 × fully_connected |
| Optimizer | adam | adam |
| Initial learning rate | 1e-4 | 1e-4 |
| Scheduler | tf_exponential_lr | tf_exponential_lr |
| Loss | custom-aggregator | custom-aggregator |
| Training limit in base YAML | 400000 | 1000000 |
| Near / far batch | 7000 / 6000 | 7000 / 6000 |
| Field evidence | Unversioned inference | Step 500000 |
| custom.airfoil_resolution | — | 501 |
| custom.alpha_max | — | 0.0 |
| custom.alpha_min | — | 0.0 |
| custom.camber_max | — | 0.0 |
| custom.camber_min | — | 0.0 |
| custom.resample_interval_steps | — | 1000 |
| custom.reynolds_number | — | 6000000.0 |
| custom.sampling_seed | — | 1701 |
| custom.thickness_max | — | 0.12 |
| custom.thickness_min | — | 0.12 |
| defaults | ["physicsnemo_default", {"optimizer": "adam"}, {"scheduler": "tf_exponential_lr"}, {"loss": "custom-aggregator"}, "_self_"] | ["physicsnemo_default", {"arch": ["fully_connected"]}, {"optimizer": "adam"}, {"scheduler": "tf_exponential_lr"}, {"loss": "custom-aggregator"}, "_self_"] |
| jit | — | false |
| network_dir | — | "network_checkpoint_ke_noslip" |
| training.max_steps | 400000 | 1000000 |
| training.rec_inference_freq | — | 1000 |

<details>
<summary>File-by-file differences</summary>

| Path relative to src | Change |
|---|---|
| airfoil_ke_corrected.py | modified |
| conf/config.yaml | modified |
| conf/loss/custom-aggregator.yaml | modified |
| custom_aggregator.py | identical |
| custom_airfoil_geometry.py | added |
| custom_airfoil_geometry_corrected.py | absent |
| custom_k_ep_corrected.py | identical |
| dynamic_sampling.py | added |
| preflight_geometry.py | added |
| sampling_solver.py | added |

</details>

[Line-by-line changes to common files](changes.diff)

The comparison follows a research question. The source and base YAML describe the available implementation. Hydra overrides, restarts and the exact code used to write an unversioned field can differ.

## What the archive shows

| Step | CD,p | CD,v | CD | CL | Cp RMSE | Cf RMSE | Median Cf ratio |
|---|---|---|---|---|---|---|---|
| 500000 | 0.000384524 | 9.59482e-05 | 0.000480472 | -0.00959214 | 0.0446976 | 0.00355559 | 0.0133962 |

Using the native quadrature on this export gives CD = 0.0146956. Taking every second and every fourth surface point in the closed polygon gives 0.000200386 and 0.000258061. This spread measures extraction sensitivity at fixed network weights.

The mean streamwise component changes from 1.00248 U∞ in the far sample to 1.00086 U∞ in the near sample. Near-field transverse RMS is 0.0493143 U∞. The near-sample mean k is 1.70312e-08 and mean ε is 1.59434e-08 in chord-based units. These are point statistics. A different sampling density changes their interpretation.

### Interpretation

The closed-contour total is only about 5.9% of the CFL3D–SA value. The native integration instead overshoots the reference. The low friction profile supplies evidence of a shear deficit independently of which quadrature is selected.

### Near and far fields

![M12 velocity, pressure and available turbulence variables](fields.png)

Each panel uses the first and 99th percentiles of its own points. Color saturation preserves spatial detail. Use the table for magnitudes and the CSV for full extrema. White gaps indicate unsampled space.

| Field | Near mean | Near RMS | Far mean | Far RMS | Invalid values |
|---|---|---|---|---|---|
| u | 1.00086 | 1.01125 | 1.00248 | 1.00375 | 0 |
| v | -4.40043e-05 | 0.0493143 | 9.5663e-05 | 0.00451101 | 0 |
| p | -0.0205277 | 0.0503808 | 0.000327185 | 0.00573487 | 0 |
| k | 1.70312e-08 | 2.41956e-08 | 1.47859e-08 | 2.68245e-08 | 0 |
| ep | 1.59434e-08 | 2.0265e-08 | 5.04536e-09 | 1.01128e-08 | 0 |

[Training log samples](loss.csv) · 5,253 entries across 1 log files. The highest recorded step is 525200 with loss 1.356e-05. Resets and duplicate log lines are retained. The loss scales depend on the objective.

## Surface and force comparisons

![Surface diagnostic for M12](surface.png)

[Surface samples](surface.csv) · Cp uses the archived upstream pressure datum. Cf uses the tangential projection of the molecular stress from automatic derivatives.

![Total drag and lift for the TMR cases](../../../figures/tmr.png)

![Pressure and skin friction against CFL3D–SA](../../../figures/tmr_profiles.png)

The dashed drag reference is 0.00819. CFL3D–SA is a low-Mach numerical comparator at Re = 6 million. M12 uses 500,000 steps, M16 and M17 use 50,000, and M15 is shown at initialization. Only M16 and M17 share the displayed nonzero budget.

## Source and reproducibility

[Solver](src/airfoil_ke_corrected.py) · [Base configuration](src/conf/config.yaml) · [Field statistics](field_statistics.csv) · [Evidence and SHA-256](evidence.csv) · [Result record](result.json)

Archive directory `giannakos/PINNs-for-turbulent-aerodynamics/k_e_noslip`. Selected near sample `outputs/airfoil_ke_corrected/network_checkpoint_ke_noslip/training_history/step_0500000/inferencers/near_field_1.vtp`.

From this case’s `src/` directory, the historical entry point is `python airfoil_ke_corrected.py`. Review the [runtime requirements](../../../docs/method.md) before launching. The saved results can be inspected without running the solver.

## Relevant literature

- [Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations](https://doi.org/10.1016/j.jcp.2018.10.045)
- [Pinned PhysicsNeMo Sym airfoil example, commit 0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c](https://github.com/NVIDIA/physicsnemo-sym/tree/0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c/examples/airfoil_pinn)
- [The numerical computation of turbulent flows](https://doi.org/10.1016/0045-7825(74)90029-2)
- [Physics-informed neural networks for solving Reynolds-averaged Navier–Stokes equations](https://doi.org/10.1063/5.0095270)
- [2D NACA 0012 Airfoil Validation Case](https://tmbwg.github.io/turbmodels/naca0012_val.html)
- [2D NACA 0012 Airfoil Validation — SA Model Results](https://tmbwg.github.io/turbmodels/naca0012_val_sa.html)
