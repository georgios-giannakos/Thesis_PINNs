# M01e · Boundary and momentum weights

[Study index](../../../README.md) · [Methods and limitations](../../../docs/method.md) · [All configurations](../../../results/matrix.csv)

## Why this case was run

Increase the wall velocity penalty and streamwise momentum weight. Inspect the speed at the wall as well as pressure. A rotation-sign inconsistency in this geometry implementation affects nonzero incidence, while the zero-angle test cannot expose it.

Comparison case · [M01c — Second baseline](../../../models/NS/M01c/README.md)

## Implementation matrix

| Setting | M01c | M01e |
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
| Training limit in base YAML | 1000000 | 100000 |
| Near / far batch | 12800 / 12800 | 17920 / 10240 |
| Field evidence | Unversioned inference | Unversioned inference |
| batch_size.airfoil | 1280 | 4096 |
| batch_size.interior_far_field | 12800 | 10240 |
| batch_size.interior_near_field | 12800 | 17920 |
| batch_size.top_bot | 512 | 1024 |
| cuda_graphs | true | false |
| scheduler.decay_rate | 0.98 | 0.95 |
| training.max_steps | 1000000 | 100000 |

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

The first boundary export gives **CD,p = 0.0191251** and **CL,p = -0.0493346** from pressure alone. Boundary speed RMS is 0.00281675 U∞. The no-slip target is zero. This measures velocity enforcement independently of the pressure integral.

The separate historical force record at step **84000** reports CD = 0.0191369, CL = 0.0494195, CD,p = 0.0191504 and CD,v = -1.35458e-05. The viscous share is -0.0707837%. The archive associates these results by run name. The individual inference export may come from a different save.

Relative to the historical comparison value 0.0161479 (Sandia Table 2, log-Re interpolation 40000–80000), the signed drag difference is +18.51%. Transition state, numerical method and field provenance limit the interpretation of that difference.

The mean streamwise component changes from 0.997993 U∞ in the far sample to 0.880363 U∞ in the near sample. Near-field transverse RMS is 0.0628535 U∞. These are point statistics. A different sampling density changes their interpretation.

### Interpretation

The boundary speed RMS falls from about 0.0072 in M01c to 0.0028 here, while absolute pressure lift rises from 0.00235 to 0.04933. Penalizing velocity at individual points leaves the upper and lower pressure integrals free to drift apart.

### Near and far fields

![M01e velocity, pressure and available turbulence variables](fields.png)

Each panel uses the first and 99th percentiles of its own points. Color saturation preserves spatial detail. Use the table for magnitudes and the CSV for full extrema. White gaps indicate unsampled space.

| Field | Near mean | Near RMS | Far mean | Far RMS | Invalid values |
|---|---|---|---|---|---|
| u | 0.880363 | 0.95487 | 0.997993 | 1.02209 | 0 |
| v | -0.000283984 | 0.0628535 | 0.000123327 | 0.0201622 | 0 |
| p | 0.0358938 | 0.0507673 | 0.0342425 | 0.0491009 | 0 |

[Training log samples](loss.csv) · 846 entries across 1 log files. The highest recorded step is 84500 with loss 0.001834. Resets and duplicate log lines are retained. The loss scales depend on the objective.

## Surface and force comparisons

![Surface diagnostic for M01e](surface.png)

[Surface samples](surface.csv) · The pressure ordinate is 2p* relative to the imposed outlet datum. An upstream pressure offset would shift the curve.

No signed Cf curve can be recovered from these boundary values alone. The export lacks the full wall-gradient tensor.

![Pressure-only drag and lift in this Reynolds cohort](../../../figures/pressure_50000.png)

The pressure-only plot uses the first archived nominal boundary of each eligible case. Compare pressure components within this chart. The historical totals below were recovered separately, with absolute lift to accommodate different lift signs.

![Historical total drag and absolute lift](../../../figures/history_50000.png)

The dashed line is the historical Sandia/Eppler comparison value interpolated in log Reynolds number between 40,000 and 80,000. The line is a numerical reference. Differences in budgets, surface extraction and transition limit comparisons.

## Source and reproducibility

[Solver](src/airfoil.py) · [Base configuration](src/conf/config.yaml) · [Field statistics](field_statistics.csv) · [Evidence and SHA-256](evidence.csv) · [Result record](result.json)

Archive directory `giannakos/old/rest/airfoil_pinn_b/naca`. Selected near sample `outputs/airfoil/inferencers/near_field_1.vtp`.

From this case’s `src/` directory, the historical entry point is `python airfoil.py`. Review the [runtime requirements](../../../docs/method.md) before launching. The saved results can be inspected without running the solver.

## Relevant literature

- [Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations](https://doi.org/10.1016/j.jcp.2018.10.045)
- [Pinned PhysicsNeMo Sym airfoil example, commit 0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c](https://github.com/NVIDIA/physicsnemo-sym/tree/0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c/examples/airfoil_pinn)
- [Aerodynamic characteristics of seven symmetrical airfoil sections through 180-degree angle of attack for use in aerodynamic analysis of vertical axis wind turbines](https://digital.library.unt.edu/ark:/67531/metadc1191254/)
