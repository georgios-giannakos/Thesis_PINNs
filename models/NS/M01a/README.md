# M01a · Parametric Adam baseline

[Study index](../../../README.md) · [Methods and limitations](../../../docs/method.md) · [All configurations](../../../results/matrix.csv)

## Why this case was run

Establish a reference for the parameterized NACA channel with a single velocity–pressure network. Variation across geometries makes the fixed symmetric section the most useful common probe.

Comparison case · [M01b — Parametric BFGS branch](../M01b/README.md)

## Implementation matrix

| Setting | M01a | M01b |
|---|---|---|
| Re (source setting) | 50,000 | 50,000 |
| Equations | Steady NS | Steady NS |
| Wall treatment | No-slip, molecular viscosity | No-slip, molecular viscosity |
| Geometry | Legacy NACA implementation | Legacy NACA implementation |
| Architecture in source | 1 × fully_connected | 1 × fully_connected |
| Optimizer | adam | bfgs |
| Initial learning rate | inherited | inherited |
| Scheduler | tf_exponential_lr | tf_exponential_lr |
| Loss | sum | sum |
| Training limit in base YAML | 100000 | 100000 |
| Near / far batch | 7000 / 7000 | 7000 / 7000 |
| Field evidence | Folder label 100000 | Unversioned inference |
| defaults | ["physicsnemo_default", {"arch": ["fully_connected"]}, {"scheduler": "tf_exponential_lr"}, {"optimizer": "adam"}, {"loss": "sum"}, "_self_"] | ["physicsnemo_default", {"arch": ["fully_connected"]}, {"scheduler": "tf_exponential_lr"}, {"optimizer": "bfgs"}, {"loss": "sum"}, "_self_"] |

[Line-by-line changes from this baseline to M01b](../M01b/changes.diff)

The comparison follows a research question. The source and base YAML describe the available implementation. Hydra overrides, restarts and the exact code used to write an unversioned field can differ.

## What the archive shows

The first boundary export gives **CD,p = 0.0325989** and **CL,p = -0.0775275** from pressure alone. Boundary speed RMS is 0.0189673 U∞. The no-slip target is zero. This measures velocity enforcement independently of the pressure integral.

The separate historical force record at step **100000** reports CD = 0.0326948, CL = 0.0778071, CD,p = 0.032576 and CD,v = 0.00011874. The viscous share is 0.363178%. The archive associates these results by run name. The individual inference export may come from a different save.

Relative to the historical comparison value 0.0161479 (Sandia Table 2, log-Re interpolation 40000–80000), the signed drag difference is +102.47%. Transition state, numerical method and field provenance limit the interpretation of that difference.

The mean streamwise component changes from 0.998574 U∞ in the far sample to 0.872133 U∞ in the near sample. Near-field transverse RMS is 0.0828031 U∞. These are point statistics. A different sampling density changes their interpretation.

### Interpretation

The strongest warning is the lift imbalance. Its magnitude exceeds twice the drag at a nominally symmetric operating point. Pressure therefore needs checking on each side before the integrated drag can be interpreted. The fixed-section control M02a addresses this ambiguity.

### Near and far fields

![M01a velocity, pressure and available turbulence variables](fields.png)

Each panel uses the first and 99th percentiles of its own points. Color saturation preserves spatial detail. Use the table for magnitudes and the CSV for full extrema. White gaps indicate unsampled space.

| Field | Near mean | Near RMS | Far mean | Far RMS | Invalid values |
|---|---|---|---|---|---|
| u | 0.872133 | 0.948396 | 0.998574 | 1.02551 | 0 |
| v | 0.00211136 | 0.0828031 | 0.000749852 | 0.0243821 | 0 |
| p | 0.0511599 | 0.0795558 | 0.0414152 | 0.0595637 | 0 |

[Training log samples](loss.csv) · 2,006 entries across 2 log files. The highest recorded step is 120500 with loss 0.0002787. Resets and duplicate log lines are retained. The loss scales depend on the objective.

## Surface and force comparisons

![Surface diagnostic for M01a](surface.png)

[Surface samples](surface.csv) · The pressure ordinate is 2p* relative to the imposed outlet datum. An upstream pressure offset would shift the curve.

No signed Cf curve can be recovered from these boundary values alone. The export lacks the full wall-gradient tensor.

![Pressure-only drag and lift in this Reynolds cohort](../../../figures/pressure_50000.png)

The pressure-only plot uses the first archived nominal boundary of each eligible case. Compare pressure components within this chart. The historical totals below were recovered separately, with absolute lift to accommodate different lift signs.

![Historical total drag and absolute lift](../../../figures/history_50000.png)

The dashed line is the historical Sandia/Eppler comparison value interpolated in log Reynolds number between 40,000 and 80,000. The line is a numerical reference. Differences in budgets, surface extraction and transition limit comparisons.

## Source and reproducibility

[Solver](src/airfoil.py) · [Base configuration](src/conf/config.yaml) · [Field statistics](field_statistics.csv) · [Evidence and SHA-256](evidence.csv) · [Result record](result.json)

Archive directory `giannakos/old/airfoil_pinn/naca_step_100000_adam/naca`. Selected near sample `outputs/airfoil/inferencers/near_field_1.vtp`.

From this case’s `src/` directory, the historical entry point is `python airfoil.py`. Review the [runtime requirements](../../../docs/method.md) before launching. The saved results can be inspected without running the solver.

## Relevant literature

- [Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations](https://doi.org/10.1016/j.jcp.2018.10.045)
- [Pinned PhysicsNeMo Sym airfoil example, commit 0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c](https://github.com/NVIDIA/physicsnemo-sym/tree/0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c/examples/airfoil_pinn)
- [Aerodynamic characteristics of seven symmetrical airfoil sections through 180-degree angle of attack for use in aerodynamic analysis of vertical axis wind turbines](https://digital.library.unt.edu/ark:/67531/metadc1191254/)
