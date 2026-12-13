# M02g · Reynolds sweep · ten million

[Study index](../../../README.md) · [Methods and limitations](../../../docs/method.md) · [All configurations](../../../results/matrix.csv)

## Why this case was run

Reduce the kinematic viscosity by another factor of ten. The steady molecular equations have no separate Reynolds-stress closure, limiting interpretation of near-wall shear at this condition.

Comparison case · [M02e — Reynolds sweep · one million](../../../models/NS/M02e/README.md)

## Implementation matrix

| Setting | M02e | M02g |
|---|---|---|
| Re (source setting) | 1,000,000 | 10,000,000 |
| Equations | Steady NS | Steady NS |
| Wall treatment | No-slip, molecular viscosity | No-slip, molecular viscosity |
| Geometry | Legacy NACA implementation | Legacy NACA implementation |
| Architecture in source | 1 × fully_connected | 1 × fully_connected |
| Optimizer | adam | adam |
| Initial learning rate | inherited | inherited |
| Scheduler | tf_exponential_lr | tf_exponential_lr |
| Loss | sum | sum |
| Training limit in base YAML | 200000 | 200000 |
| Near / far batch | 7000 / 7000 | 7000 / 7000 |
| Field evidence | Unversioned inference | Unversioned inference |

<details>
<summary>File-by-file differences</summary>

| Path relative to src | Change |
|---|---|
| airfoil.py | modified |
| conf/config.yaml | modified |
| custom_airfoil_geometry.py | identical |

</details>

[Line-by-line changes to common files](changes.diff)

The comparison follows a research question. The source and base YAML describe the available implementation. Hydra overrides, restarts and the exact code used to write an unversioned field can differ.

## What the archive shows

The first boundary export gives **CD,p = 0.00199978** and **CL,p = 0.00287293** from pressure alone. Boundary speed RMS is 0.000842922 U∞. The no-slip target is zero. This measures velocity enforcement independently of the pressure integral.

The separate historical force record at step **200000** reports CD = 0.00190272, CL = -0.00262181, CD,p = 0.00187277 and CD,v = 2.99561e-05. The viscous share is 1.57438%. The archive associates these results by run name. The individual inference export may come from a different save.

Relative to the historical comparison value 0.0054 (Sandia Table 2, Eppler), the signed drag difference is -64.76%. Transition state, numerical method and field provenance limit the interpretation of that difference.

The mean streamwise component changes from 1.00025 U∞ in the far sample to 1.01331 U∞ in the near sample. Near-field transverse RMS is 0.0537134 U∞. These are point statistics. A different sampling density changes their interpretation.

### Interpretation

At the same recorded step as M02e, the historical viscous term decreases by roughly an order of magnitude while the pressure term increases. This explains why total drag changes so little. The trend alone gives no evidence that the turbulent boundary layer is resolved.

### Near and far fields

![M02g velocity, pressure and available turbulence variables](fields.png)

Each panel uses the first and 99th percentiles of its own points. Color saturation preserves spatial detail. Use the table for magnitudes and the CSV for full extrema. White gaps indicate unsampled space.

| Field | Near mean | Near RMS | Far mean | Far RMS | Invalid values |
|---|---|---|---|---|---|
| u | 1.01331 | 1.01781 | 1.00025 | 1.00183 | 0 |
| v | -0.00054152 | 0.0537134 | -3.87e-05 | 0.0116033 | 0 |
| p | -0.0212547 | 0.0546132 | -0.00191579 | 0.0133426 | 0 |

[Training log samples](loss.csv) · 2,008 entries across 1 log files. The highest recorded step is 200000 with loss 1.399e-05. Resets and duplicate log lines are retained. The loss scales depend on the objective.

## Surface and force comparisons

![Surface diagnostic for M02g](surface.png)

[Surface samples](surface.csv) · The pressure ordinate is 2p* relative to the imposed outlet datum. An upstream pressure offset would shift the curve.

No signed Cf curve can be recovered from these boundary values alone. The export lacks the full wall-gradient tensor.

![Pressure-only drag and lift in this Reynolds cohort](../../../figures/pressure_10000000.png)

The pressure-only plot uses the first archived nominal boundary of each eligible case. Compare pressure components within this chart. The historical totals below were recovered separately, with absolute lift to accommodate different lift signs.

![Historical total drag and absolute lift](../../../figures/history_10000000.png)

The dashed line is the historical Sandia/Eppler comparison value. The line is a numerical reference. Differences in budgets, surface extraction and transition limit comparisons.

## Source and reproducibility

[Solver](src/airfoil.py) · [Base configuration](src/conf/config.yaml) · [Field statistics](field_statistics.csv) · [Evidence and SHA-256](evidence.csv) · [Result record](result.json)

Archive directory `giannakos/old/0012_0deg/ns/ree7/naca`. Selected near sample `outputs/airfoil/inferencers/near_field_1.vtp`.

From this case’s `src/` directory, the historical entry point is `python airfoil.py`. Review the [runtime requirements](../../../docs/method.md) before launching. The saved results can be inspected without running the solver.

## Relevant literature

- [Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations](https://doi.org/10.1016/j.jcp.2018.10.045)
- [Pinned PhysicsNeMo Sym airfoil example, commit 0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c](https://github.com/NVIDIA/physicsnemo-sym/tree/0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c/examples/airfoil_pinn)
- [Aerodynamic characteristics of seven symmetrical airfoil sections through 180-degree angle of attack for use in aerodynamic analysis of vertical axis wind turbines](https://digital.library.unt.edu/ark:/67531/metadc1191254/)
