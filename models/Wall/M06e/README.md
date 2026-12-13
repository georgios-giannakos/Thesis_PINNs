# M06e · 22E · constant near-field weights

[Study index](../../../README.md) · [Methods and limitations](../../../docs/method.md) · [All configurations](../../../results/matrix.csv)

## Why this case was run

Remove the distance factor from selected near-field residuals. This preserves weight near the wall, where large gradients also make training sensitive to point placement.

Comparison case · [M06d — 22D · tangential velocity enforcement](../../../models/Wall/M06d/README.md)

## Implementation matrix

| Setting | M06d | M06e |
|---|---|---|
| Re (source setting) | 1,000,000 | 1,000,000 |
| Equations | Steady RANS, k–ε | Steady RANS, k–ε |
| Wall treatment | Wall law with prescribed distance | Wall law with prescribed distance |
| Geometry | Legacy NACA implementation | Legacy NACA implementation |
| Architecture in source | 3 × fourier, 1 × fully_connected | 3 × fourier, 1 × fully_connected |
| Optimizer | adam | adam |
| Initial learning rate | 1e-4 | 1e-4 |
| Scheduler | tf_exponential_lr | tf_exponential_lr |
| Loss | custom-aggregator | custom-aggregator |
| Training limit in base YAML | 400000 | 400000 |
| Near / far batch | 7000 / 7000 | 7000 / 7000 |
| Field evidence | Unversioned inference | Unversioned inference |

<details>
<summary>File-by-file differences</summary>

| Path relative to src | Change |
|---|---|
| airfoil_ke_wf.py | modified |
| conf/config.yaml | identical |
| conf/loss/custom-aggregator.yaml | identical |
| custom_aggregator.py | identical |
| custom_airfoil_geometry.py | identical |
| custom_k_ep_ls.py | identical |

</details>

[Line-by-line changes to common files](changes.diff)

The comparison follows a research question. The source and base YAML describe the available implementation. Hydra overrides, restarts and the exact code used to write an unversioned field can differ.

## What the archive shows

The first boundary export gives **CD,p = 0.0266924** and **CL,p = -0.00120829** from pressure alone. Boundary speed RMS is 0.511217 U∞. At a wall-law sample, finite tangential speed is expected. Its physical interpretation depends on the offset.

The mean streamwise component changes from 1.00068 U∞ in the far sample to 0.990504 U∞ in the near sample. Near-field transverse RMS is 0.0487083 U∞. The near-sample mean k is 0.0104919 and mean ε is 0.00271394 in chord-based units. These are point statistics. A different sampling density changes their interpretation.

### Interpretation

Pressure lift is closer to zero than in M06d, yet pressure drag rises from about 0.01734 to 0.02669. Constant near-field weighting preserves a penalty close to the wall. Symmetry alone gives no assurance of accurate streamwise pressure recovery.

### Near and far fields

![M06e velocity, pressure and available turbulence variables](fields.png)

Each panel uses the first and 99th percentiles of its own points. Color saturation preserves spatial detail. Use the table for magnitudes and the CSV for full extrema. White gaps indicate unsampled space.

| Field | Near mean | Near RMS | Far mean | Far RMS | Invalid values |
|---|---|---|---|---|---|
| u | 0.990504 | 0.999681 | 1.00068 | 1.00251 | 0 |
| v | -0.000261263 | 0.0487083 | 0.000171829 | 0.0113343 | 0 |
| p | -0.0210733 | 0.0529664 | 3.28534e-05 | 0.0135381 | 0 |
| k | 0.0104919 | 0.0111952 | 0.00286176 | 0.00392174 | 0 |
| ep | 0.00271394 | 0.00443527 | 0.000530698 | 0.00111803 | 0 |

[Training log samples](loss.csv) · 1,274 entries across 1 log files. The highest recorded step is 127300 with loss 0.6673. Resets and duplicate log lines are retained. The loss scales depend on the objective.

## Surface and force comparisons

![Surface diagnostic for M06e](surface.png)

[Surface samples](surface.csv) · The pressure ordinate is 2p* relative to the imposed outlet datum. An upstream pressure offset would shift the curve.

The friction ordinate is 2(uτ/U∞)². Squaring removes direction. It cannot establish the sign of shear in reversed flow.

![Pressure-only drag and lift in this Reynolds cohort](../../../figures/pressure_1000000.png)

The pressure-only plot uses the first archived nominal boundary of each eligible case. Compare pressure components within this chart. The historical totals below were recovered separately, with absolute lift to accommodate different lift signs.

![Historical total drag and absolute lift](../../../figures/history_1000000.png)

The dashed line is the historical Sandia/Eppler comparison value. The line is a numerical reference. Differences in budgets, surface extraction and transition limit comparisons.

### Ver1 comparison at the same nominal Reynolds number

![Original pressure curves with XFOIL](../../../figures/ver1_cp.png)

![Original shear estimates with XFOIL](../../../figures/ver1_cf.png)

The historical plots cover M02e, M03 and M06b only. They compare the thesis pressure datum and alternative shear estimates with XFOIL. XFOIL is a numerical airfoil calculation. Local reference pressure and transition assumptions must be reconciled before quoting pointwise errors.

## Source and reproducibility

[Solver](src/airfoil_ke_wf.py) · [Base configuration](src/conf/config.yaml) · [Field statistics](field_statistics.csv) · [Evidence and SHA-256](evidence.csv) · [Result record](result.json)

Archive directory `giannakos/old/0012_0deg/ke_wf/ree6_22E`. Selected near sample `outputs/airfoil_ke_wf/network_checkpoint/inferencers/near_field_1.vtp`.

From this case’s `src/` directory, the historical entry point is `python airfoil_ke_wf.py`. Review the [runtime requirements](../../../docs/method.md) before launching. The saved results can be inspected without running the solver.

Check the initialization directory in the archived YAML. M06a also depends on the frozen friction-velocity lookup weights. These weights are external to the code archive.

## Relevant literature

- [Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations](https://doi.org/10.1016/j.jcp.2018.10.045)
- [Pinned PhysicsNeMo Sym airfoil example, commit 0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c](https://github.com/NVIDIA/physicsnemo-sym/tree/0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c/examples/airfoil_pinn)
- [The numerical computation of turbulent flows](https://doi.org/10.1016/0045-7825(74)90029-2)
- [Physics-informed neural networks for solving Reynolds-averaged Navier–Stokes equations](https://doi.org/10.1063/5.0095270)
- [PhysicsNeMo Sym — Two Equation Turbulent Channel](https://docs.nvidia.com/physicsnemo/25.11/physicsnemo-sym/user_guide/intermediate/two_equation_turbulent_channel.html)
- [Aerodynamic characteristics of seven symmetrical airfoil sections through 180-degree angle of attack for use in aerodynamic analysis of vertical axis wind turbines](https://digital.library.unt.edu/ark:/67531/metadc1191254/)
