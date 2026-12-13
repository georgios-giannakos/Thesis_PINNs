# M02a · Fixed section at Re 50,000 · shorter run

[Study index](../../../README.md) · [Methods and limitations](../../../docs/method.md) · [All configurations](../../../results/matrix.csv)

## Why this case was run

Remove the variation in geometry and incidence to focus training on the zero-angle section. This helps separate parameter interpolation from errors at the nominal operating point.

Comparison case · [M01a — Parametric Adam baseline](../../../models/NS/M01a/README.md)

## Implementation matrix

| Setting | M01a | M02a |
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
| Training limit in base YAML | 100000 | 100000 |
| Near / far batch | 7000 / 7000 | 7000 / 7000 |
| Field evidence | Folder label 100000 | Unversioned inference |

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

The first boundary export gives **CD,p = 0.00706402** and **CL,p = 0.00408456** from pressure alone. Boundary speed RMS is 0.00154727 U∞. The no-slip target is zero. This measures velocity enforcement independently of the pressure integral.

The separate historical force record at step **100000** reports CD = 0.0100736, CL = -0.0039073, CD,p = 0.00695925 and CD,v = 0.00311435. The viscous share is 30.916%. The archive associates these results by run name. The individual inference export may come from a different save.

Relative to the historical comparison value 0.0161479 (Sandia Table 2, log-Re interpolation 40000–80000), the signed drag difference is -37.62%. Transition state, numerical method and field provenance limit the interpretation of that difference.

The mean streamwise component changes from 1.00014 U∞ in the far sample to 1.00836 U∞ in the near sample. Near-field transverse RMS is 0.0566961 U∞. These are point statistics. A different sampling density changes their interpretation.

### Interpretation

At the shared historical step of 100,000, absolute lift falls from 0.0778 in M01a to 0.00391. The viscous share also rises sharply. Geometry specialization and the shear reconstruction both matter to this comparison, so the change in total force cannot isolate generalization error.

### Near and far fields

![M02a velocity, pressure and available turbulence variables](fields.png)

Each panel uses the first and 99th percentiles of its own points. Color saturation preserves spatial detail. Use the table for magnitudes and the CSV for full extrema. White gaps indicate unsampled space.

| Field | Near mean | Near RMS | Far mean | Far RMS | Invalid values |
|---|---|---|---|---|---|
| u | 1.00836 | 1.01542 | 1.00014 | 1.00169 | 0 |
| v | -0.000551475 | 0.0566961 | -1.60234e-05 | 0.012378 | 0 |
| p | -0.0248346 | 0.0587799 | -0.00209006 | 0.0172588 | 0 |

[Training log samples](loss.csv) · 1,007 entries across 1 log files. The highest recorded step is 100000 with loss 2.583e-05. Resets and duplicate log lines are retained. The loss scales depend on the objective.

## Surface and force comparisons

![Surface diagnostic for M02a](surface.png)

[Surface samples](surface.csv) · The pressure ordinate is 2p* relative to the imposed outlet datum. An upstream pressure offset would shift the curve.

No signed Cf curve can be recovered from these boundary values alone. The export lacks the full wall-gradient tensor.

![Pressure-only drag and lift in this Reynolds cohort](../../../figures/pressure_50000.png)

The pressure-only plot uses the first archived nominal boundary of each eligible case. Compare pressure components within this chart. The historical totals below were recovered separately, with absolute lift to accommodate different lift signs.

![Historical total drag and absolute lift](../../../figures/history_50000.png)

The dashed line is the historical Sandia/Eppler comparison value interpolated in log Reynolds number between 40,000 and 80,000. The line is a numerical reference. Differences in budgets, surface extraction and transition limit comparisons.

## Source and reproducibility

[Solver](src/airfoil.py) · [Base configuration](src/conf/config.yaml) · [Field statistics](field_statistics.csv) · [Evidence and SHA-256](evidence.csv) · [Result record](result.json)

Archive directory `giannakos/old/0012_0deg/ns/airfoil_pinn_0deg_re5e4/0deg_step100000`. Selected near sample `outputs/airfoil/inferencers/near_field_1.vtp`.

From this case’s `src/` directory, the historical entry point is `python airfoil.py`. Review the [runtime requirements](../../../docs/method.md) before launching. The saved results can be inspected without running the solver.

## Relevant literature

- [Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations](https://doi.org/10.1016/j.jcp.2018.10.045)
- [Pinned PhysicsNeMo Sym airfoil example, commit 0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c](https://github.com/NVIDIA/physicsnemo-sym/tree/0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c/examples/airfoil_pinn)
- [Aerodynamic characteristics of seven symmetrical airfoil sections through 180-degree angle of attack for use in aerodynamic analysis of vertical axis wind turbines](https://digital.library.unt.edu/ark:/67531/metadc1191254/)
