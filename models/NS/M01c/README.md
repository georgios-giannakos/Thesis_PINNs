# M01c · Second baseline

[Study index](../../../README.md) · [Methods and limitations](../../../docs/method.md) · [All configurations](../../../results/matrix.csv)

## Why this case was run

Check the baseline under a different training schedule. The solver body matches the earlier Adam implementation after comments and whitespace are removed. A second execution provides a useful check on sensitivity to training history.

Comparison case · [M01a — Parametric Adam baseline](../../../models/NS/M01a/README.md)

## Implementation matrix

| Setting | M01a | M01c |
|---|---|---|
| Re (source setting) | 50,000 | 50,000 |
| Equations | Steady NS | Steady NS |
| Wall treatment | No-slip, molecular viscosity | No-slip, molecular viscosity |
| Geometry | Legacy NACA implementation | Legacy NACA implementation |
| Architecture in source | 1 × fully_connected | 1 × fully_connected |
| Optimizer | adam | adam |
| Initial learning rate | inherited | inherited |
| Scheduler | tf_exponential_lr | tf_exponential_lr |
| Loss | sum | sum |
| Training limit in base YAML | 100000 | 1000000 |
| Near / far batch | 7000 / 7000 | 12800 / 12800 |
| Field evidence | Folder label 100000 | Unversioned inference |
| batch_size.airfoil | 640 | 1280 |
| batch_size.interior_far_field | 7000 | 12800 |
| batch_size.interior_near_field | 7000 | 12800 |
| cuda_graphs | false | true |
| scheduler.decay_rate | 0.95 | 0.98 |
| training.max_steps | 100000 | 1000000 |

<details>
<summary>File-by-file differences</summary>

| Path relative to src | Change |
|---|---|
| airfoil.py | modified |
| conf/config.yaml | modified |
| custom_airfoil_geometry.py | modified |

</details>

[Line-by-line changes to common files](changes.diff)

The comparison follows a research question. The source and base YAML describe the available implementation. Hydra overrides, restarts and the exact code used to write an unversioned field can differ.

## What the archive shows

The first boundary export gives **CD,p = 0.0241799** and **CL,p = -0.00235491** from pressure alone. Boundary speed RMS is 0.00722432 U∞. The no-slip target is zero. This measures velocity enforcement independently of the pressure integral.

The separate historical force record at step **9000** reports CD = 0.0242292, CL = 0.00250514, CD,p = 0.0242404 and CD,v = -1.12318e-05. The viscous share is -0.0463566%. The archive associates these results by run name. The individual inference export may come from a different save.

Relative to the historical comparison value 0.0161479 (Sandia Table 2, log-Re interpolation 40000–80000), the signed drag difference is +50.05%. Transition state, numerical method and field provenance limit the interpretation of that difference.

The mean streamwise component changes from 0.998804 U∞ in the far sample to 0.839152 U∞ in the near sample. Near-field transverse RMS is 0.0774553 U∞. These are point statistics. A different sampling density changes their interpretation.

### Interpretation

The pressure lift magnitude falls from 0.07753 in M01a to 0.00235 here. Symmetry improves much more than total drag accuracy. The slightly negative historical viscous contribution makes the traction reconstruction a separate source of uncertainty.

### Near and far fields

![M01c velocity, pressure and available turbulence variables](fields.png)

Each panel uses the first and 99th percentiles of its own points. Color saturation preserves spatial detail. Use the table for magnitudes and the CSV for full extrema. White gaps indicate unsampled space.

| Field | Near mean | Near RMS | Far mean | Far RMS | Invalid values |
|---|---|---|---|---|---|
| u | 0.839152 | 0.930209 | 0.998804 | 1.02455 | 0 |
| v | -0.00110479 | 0.0774553 | -0.00229529 | 0.0236472 | 0 |
| p | 0.0267975 | 0.057138 | 0.0343913 | 0.053243 | 0 |

[Training log samples](loss.csv) · 10 entries across 1 log files. The highest recorded step is 9900 with loss 0.006194. Resets and duplicate log lines are retained. The loss scales depend on the objective.

## Surface and force comparisons

![Surface diagnostic for M01c](surface.png)

[Surface samples](surface.csv) · The pressure ordinate is 2p* relative to the imposed outlet datum. An upstream pressure offset would shift the curve.

No signed Cf curve can be recovered from these boundary values alone. The export lacks the full wall-gradient tensor.

![Pressure-only drag and lift in this Reynolds cohort](../../../figures/pressure_50000.png)

The pressure-only plot uses the first archived nominal boundary of each eligible case. Compare pressure components within this chart. The historical totals below were recovered separately, with absolute lift to accommodate different lift signs.

![Historical total drag and absolute lift](../../../figures/history_50000.png)

The dashed line is the historical Sandia/Eppler comparison value interpolated in log Reynolds number between 40,000 and 80,000. The line is a numerical reference. Differences in budgets, surface extraction and transition limit comparisons.

## Source and reproducibility

[Solver](src/airfoil.py) · [Base configuration](src/conf/config.yaml) · [Field statistics](field_statistics.csv) · [Evidence and SHA-256](evidence.csv) · [Result record](result.json)

Archive directory `giannakos/old/rest/airfoil_pinn_2/naca`. Selected near sample `outputs/airfoil/inferencers/near_field_1.vtp`.

From this case’s `src/` directory, the historical entry point is `python airfoil.py`. Review the [runtime requirements](../../../docs/method.md) before launching. The saved results can be inspected without running the solver.

## Relevant literature

- [Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations](https://doi.org/10.1016/j.jcp.2018.10.045)
- [Pinned PhysicsNeMo Sym airfoil example, commit 0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c](https://github.com/NVIDIA/physicsnemo-sym/tree/0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c/examples/airfoil_pinn)
- [Aerodynamic characteristics of seven symmetrical airfoil sections through 180-degree angle of attack for use in aerodynamic analysis of vertical axis wind turbines](https://digital.library.unt.edu/ark:/67531/metadc1191254/)
