# M07b · 22E · ten million

[Study index](../../../README.md) · [Methods and limitations](../../../docs/method.md) · [All configurations](../../../results/matrix.csv)

## Why this case was run

Transfer the 22E formulation to a tenfold increase in Reynolds number. Fixed geometric distances correspond to different wall coordinates as viscosity changes.

Comparison case · [M06e — 22E · constant near-field weights](../../../models/Wall/M06e/README.md)

## Implementation matrix

| Setting | M06e | M07b |
|---|---|---|
| Re (source setting) | 1,000,000 | 10,000,000 |
| Equations | Steady RANS, k–ε | Steady RANS, k–ε |
| Wall treatment | Wall law with prescribed distance | Wall law with prescribed distance |
| Geometry | Legacy NACA implementation | Legacy NACA implementation |
| Architecture in source | 3 × fourier, 1 × fully_connected | 3 × fourier, 1 × fully_connected |
| Optimizer | adam | adam |
| Initial learning rate | 1e-4 | 1e-4 |
| Scheduler | tf_exponential_lr | tf_exponential_lr |
| Loss | custom-aggregator | custom-aggregator |
| Training limit in base YAML | 400000 | 200000 |
| Near / far batch | 7000 / 7000 | 7000 / 7000 |
| Field evidence | Unversioned inference | Unversioned inference |
| training.max_steps | 400000 | 200000 |

<details>
<summary>File-by-file differences</summary>

| Path relative to src | Change |
|---|---|
| airfoil_ke_wf.py | modified |
| conf/config.yaml | modified |
| conf/loss/custom-aggregator.yaml | identical |
| custom_aggregator.py | identical |
| custom_airfoil_geometry.py | identical |
| custom_k_ep_ls.py | identical |

</details>

[Line-by-line changes to common files](changes.diff)

The comparison follows a research question. The source and base YAML describe the available implementation. Hydra overrides, restarts and the exact code used to write an unversioned field can differ.

## What the archive shows

The first boundary export gives **CD,p = 0.00543673** and **CL,p = 0.000100658** from pressure alone. Boundary speed RMS is 0.251487 U∞. At a wall-law sample, finite tangential speed is expected. Its physical interpretation depends on the offset.

The mean streamwise component changes from 0.98955 U∞ in the far sample to 0.921248 U∞ in the near sample. Near-field transverse RMS is 0.0232816 U∞. The near-sample mean k is 0.000613282 and mean ε is 0.00110117 in chord-based units. These are point statistics. A different sampling density changes their interpretation.

### Interpretation

Pressure drag of approximately 0.00544 happens to be close to the historical total-drag comparison of 0.0054. Any appreciable positive net friction would increase total drag. The unsigned wall-law ordinate cannot determine the missing signed integral.

### Near and far fields

![M07b velocity, pressure and available turbulence variables](fields.png)

Each panel uses the first and 99th percentiles of its own points. Color saturation preserves spatial detail. Use the table for magnitudes and the CSV for full extrema. White gaps indicate unsampled space.

| Field | Near mean | Near RMS | Far mean | Far RMS | Invalid values |
|---|---|---|---|---|---|
| u | 0.921248 | 0.949907 | 0.98955 | 0.998432 | 0 |
| v | 0.000382643 | 0.0232816 | 0.00119039 | 0.0103865 | 0 |
| p | -0.00561887 | 0.0120827 | 0.00383614 | 0.00888769 | 0 |
| k | 0.000613282 | 0.000794708 | 0.000288941 | 0.000446578 | 0 |
| ep | 0.00110117 | 0.00303245 | 0.000375098 | 0.00520282 | 0 |

[Training log samples](loss.csv) · 209 entries across 1 log files. The highest recorded step is 20800 with loss 3.66. Resets and duplicate log lines are retained. The loss scales depend on the objective.

## Surface and force comparisons

![Surface diagnostic for M07b](surface.png)

[Surface samples](surface.csv) · The pressure ordinate is 2p* relative to the imposed outlet datum. An upstream pressure offset would shift the curve.

The friction ordinate is 2(uτ/U∞)². Squaring removes direction. It cannot establish the sign of shear in reversed flow.

![Pressure-only drag and lift in this Reynolds cohort](../../../figures/pressure_10000000.png)

The pressure-only plot uses the first archived nominal boundary of each eligible case. Compare pressure components within this chart. The historical totals below were recovered separately, with absolute lift to accommodate different lift signs.

![Historical total drag and absolute lift](../../../figures/history_10000000.png)

The dashed line is the historical Sandia/Eppler comparison value. The line is a numerical reference. Differences in budgets, surface extraction and transition limit comparisons.

## Source and reproducibility

[Solver](src/airfoil_ke_wf.py) · [Base configuration](src/conf/config.yaml) · [Field statistics](field_statistics.csv) · [Evidence and SHA-256](evidence.csv) · [Result record](result.json)

Archive directory `giannakos/old/0012_0deg/ke_wf/ree7_22E`. Selected near sample `outputs/airfoil_ke_wf/network_checkpoint/inferencers/near_field_1.vtp`.

From this case’s `src/` directory, the historical entry point is `python airfoil_ke_wf.py`. Review the [runtime requirements](../../../docs/method.md) before launching. The saved results can be inspected without running the solver.

Check the initialization directory in the archived YAML. M06a also depends on the frozen friction-velocity lookup weights. These weights are external to the code archive.

## Relevant literature

- [Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations](https://doi.org/10.1016/j.jcp.2018.10.045)
- [Pinned PhysicsNeMo Sym airfoil example, commit 0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c](https://github.com/NVIDIA/physicsnemo-sym/tree/0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c/examples/airfoil_pinn)
- [The numerical computation of turbulent flows](https://doi.org/10.1016/0045-7825(74)90029-2)
- [Physics-informed neural networks for solving Reynolds-averaged Navier–Stokes equations](https://doi.org/10.1063/5.0095270)
- [PhysicsNeMo Sym — Two Equation Turbulent Channel](https://docs.nvidia.com/physicsnemo/25.11/physicsnemo-sym/user_guide/intermediate/two_equation_turbulent_channel.html)
- [Aerodynamic characteristics of seven symmetrical airfoil sections through 180-degree angle of attack for use in aerodynamic analysis of vertical axis wind turbines](https://digital.library.unt.edu/ark:/67531/metadc1191254/)
