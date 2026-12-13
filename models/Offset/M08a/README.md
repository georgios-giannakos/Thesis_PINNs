# M08a · Ver2 A · displaced wall

[Study index](../../../README.md) · [Methods and limitations](../../../docs/method.md) · [All configurations](../../../results/matrix.csv)

## Why this case was run

Move the evaluation point off the wall using the fluid-normal convention. This addresses the distance-only implementation. Separate far-region constraint samples reveal the actual spatial coverage.

Comparison case · [M06b — Explicit wall-distance node](../../../models/Wall/M06b/README.md)

## Implementation matrix

| Setting | M06b | M08a |
|---|---|---|
| Re (source setting) | 1,000,000 | 1,000,000 |
| Equations | Steady RANS, k–ε | Steady RANS, k–ε |
| Wall treatment | Wall law with prescribed distance | Wall law at displaced samples |
| Geometry | Legacy NACA implementation | Legacy NACA implementation |
| Architecture in source | 3 × fourier, 1 × fully_connected | 3 × fourier, 1 × fully_connected |
| Optimizer | adam | adam |
| Initial learning rate | 1e-4 | 0.0001 |
| Scheduler | tf_exponential_lr | tf_exponential_lr |
| Loss | custom-aggregator | sum |
| Training limit in base YAML | 400000 | 400000 |
| Near / far batch | 7000 / 7000 | 7000 / 7000 |
| Field evidence | Unversioned inference | Near inference, far constraints |
| defaults | ["physicsnemo_default", {"arch": ["fourier", "fully_connected"]}, {"optimizer": "adam"}, {"scheduler": "tf_exponential_lr"}, {"loss": "custom-aggregator"}, "_self_"] | ["physicsnemo_default", {"arch": ["fourier", "fully_connected"]}, {"optimizer": "adam"}, {"scheduler": "tf_exponential_lr"}, {"loss": "sum"}, "_self_"] |
| initialization_network_dir | "../u_tau_lookup/network_checkpoint/" | — |
| optimizer.lr | "1e-4" | 0.0001 |

<details>
<summary>File-by-file differences</summary>

| Path relative to src | Change |
|---|---|
| airfoil_ke_wf.py | modified |
| conf/config.yaml | modified |
| conf/loss/custom-aggregator.yaml | absent |
| custom_aggregator.py | absent |
| custom_airfoil_geometry.py | modified |
| custom_k_ep_ls.py | modified |

</details>

[Line-by-line changes to common files](changes.diff)

The comparison follows a research question. The source and base YAML describe the available implementation. Hydra overrides, restarts and the exact code used to write an unversioned field can differ.

## What the archive shows

The mean streamwise component changes from 1.01177 U∞ in the far sample to 0.893199 U∞ in the near sample. Near-field transverse RMS is 0.086612 U∞. The near-sample mean k is 1.67747e-06 and mean ε is 1.20954e-07 in chord-based units. These are point statistics. A different sampling density changes their interpretation.

### Interpretation

The near-sample streamwise mean is below the far-sample mean, but the two regions were collected by different mechanisms. This difference includes sampling effects. Comparing the displacement formula and sample coordinates takes precedence over interpreting a wake deficit.

### Near and far fields

![M08a velocity, pressure and available turbulence variables](fields.png)

Each panel uses the first and 99th percentiles of its own points. Color saturation preserves spatial detail. Use the table for magnitudes and the CSV for full extrema. White gaps indicate unsampled space.

| Field | Near mean | Near RMS | Far mean | Far RMS | Invalid values |
|---|---|---|---|---|---|
| u | 0.893199 | 0.960587 | 1.01177 | 1.01502 | 0 |
| v | 0.00217966 | 0.086612 | -0.000141106 | 0.00975223 | 0 |
| p | -0.0201028 | 0.0689009 | 0.011555 | 0.0173716 | 0 |
| k | 1.67747e-06 | 1.85351e-06 | 1.20876e-06 | 1.4101e-06 | 0 |
| ep | 1.20954e-07 | 1.21751e-07 | 1.66022e-07 | 1.9686e-07 | 0 |

[Training log samples](loss.csv) · 4,009 entries across 1 log files. The highest recorded step is 400000 with loss 2.681e-05. Resets and duplicate log lines are retained. The loss scales depend on the objective.

## Surface and force comparisons

The saved arrays lack a usable paired pressure and shear surface. The following comparisons provide context from related cases. This case contributes no inferred load to those charts.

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

Archive directory `giannakos/old/ver2/A`. Selected near sample `outputs/airfoil_ke_wf/network_checkpoint/inferencers/AirfoilNearFieldInference.vtp`.

From this case’s `src/` directory, the historical entry point is `python airfoil_ke_wf.py`. Review the [runtime requirements](../../../docs/method.md) before launching. The saved results can be inspected without running the solver.

## Relevant literature

- [Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations](https://doi.org/10.1016/j.jcp.2018.10.045)
- [Pinned PhysicsNeMo Sym airfoil example, commit 0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c](https://github.com/NVIDIA/physicsnemo-sym/tree/0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c/examples/airfoil_pinn)
- [The numerical computation of turbulent flows](https://doi.org/10.1016/0045-7825(74)90029-2)
- [Physics-informed neural networks for solving Reynolds-averaged Navier–Stokes equations](https://doi.org/10.1063/5.0095270)
- [PhysicsNeMo Sym — Two Equation Turbulent Channel](https://docs.nvidia.com/physicsnemo/25.11/physicsnemo-sym/user_guide/intermediate/two_equation_turbulent_channel.html)
- [Aerodynamic characteristics of seven symmetrical airfoil sections through 180-degree angle of attack for use in aerodynamic analysis of vertical axis wind turbines](https://digital.library.unt.edu/ark:/67531/metadc1191254/)
