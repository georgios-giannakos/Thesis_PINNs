# M02e · Reynolds sweep · one million

[Study index](../../../README.md) · [Methods and limitations](../../../docs/method.md) · [All configurations](../../../results/matrix.csv)

## Why this case was run

Establish the high-Re single-network comparison before adding turbulence transport. At this Reynolds number small shear makes total drag particularly sensitive to velocity-gradient recovery.

Comparison case · [M02b — Fixed section at Re 50,000 · longer run](../../../models/NS/M02b/README.md)

## Implementation matrix

| Setting | M02b | M02e |
|---|---|---|
| Re (source setting) | 50,000 | 1,000,000 |
| Equations | Steady NS | Steady NS |
| Wall treatment | No-slip, molecular viscosity | No-slip, molecular viscosity |
| Geometry | Legacy NACA implementation | Legacy NACA implementation |
| Architecture in source | 1 × fully_connected | 1 × fully_connected |
| Optimizer | adam | adam |
| Initial learning rate | inherited | inherited |
| Scheduler | tf_exponential_lr | tf_exponential_lr |
| Loss | sum | sum |
| Training limit in base YAML | 500000 | 200000 |
| Near / far batch | 7000 / 7000 | 7000 / 7000 |
| Field evidence | Unversioned inference | Unversioned inference |
| training.max_steps | 500000 | 200000 |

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

The first boundary export gives **CD,p = 0.00152548** and **CL,p = 0.00394196** from pressure alone. Boundary speed RMS is 0.000750493 U∞. The no-slip target is zero. This measures velocity enforcement independently of the pressure integral.

The separate historical force record at step **200000** reports CD = 0.00173391, CL = -0.00367529, CD,p = 0.00139995 and CD,v = 0.000333952. The viscous share is 19.2601%. The archive associates these results by run name. The individual inference export may come from a different save.

Relative to the historical comparison value 0.0065 (Sandia Table 2, Eppler), the signed drag difference is -73.32%. Transition state, numerical method and field provenance limit the interpretation of that difference.

The mean streamwise component changes from 1.00009 U∞ in the far sample to 1.01399 U∞ in the near sample. Near-field transverse RMS is 0.0536789 U∞. These are point statistics. A different sampling density changes their interpretation.

### Interpretation

The fixed section has small wall velocity error but the historical total reaches only about 27% of the numerical comparison. A velocity value at the wall does not constrain its normal derivative sufficiently to determine shear. M03 tests whether adding turbulent transport closes the gap.

### Near and far fields

![M02e velocity, pressure and available turbulence variables](fields.png)

Each panel uses the first and 99th percentiles of its own points. Color saturation preserves spatial detail. Use the table for magnitudes and the CSV for full extrema. White gaps indicate unsampled space.

| Field | Near mean | Near RMS | Far mean | Far RMS | Invalid values |
|---|---|---|---|---|---|
| u | 1.01399 | 1.01795 | 1.00009 | 1.00158 | 0 |
| v | -0.0005718 | 0.0536789 | -5.7791e-05 | 0.0115649 | 0 |
| p | -0.0213918 | 0.0545538 | -0.00145651 | 0.0217089 | 0 |

[Training log samples](loss.csv) · 2,001 entries across 1 log files. The highest recorded step is 200000 with loss 1.776e-05. Resets and duplicate log lines are retained. The loss scales depend on the objective.

## Surface and force comparisons

![Surface diagnostic for M02e](surface.png)

[Surface samples](surface.csv) · The pressure ordinate is 2p* relative to the imposed outlet datum. An upstream pressure offset would shift the curve.

No signed Cf curve can be recovered from these boundary values alone. The export lacks the full wall-gradient tensor.

![Pressure-only drag and lift in this Reynolds cohort](../../../figures/pressure_1000000.png)

The pressure-only plot uses the first archived nominal boundary of each eligible case. Compare pressure components within this chart. The historical totals below were recovered separately, with absolute lift to accommodate different lift signs.

![Historical total drag and absolute lift](../../../figures/history_1000000.png)

The dashed line is the historical Sandia/Eppler comparison value. The line is a numerical reference. Differences in budgets, surface extraction and transition limit comparisons.

### Ver1 comparison at the same nominal Reynolds number

![Original pressure curves with XFOIL](../../../figures/ver1_cp.png)

![Original shear estimates with XFOIL](../../../figures/ver1_cf.png)

The historical plots cover M02e, M03 and M06b only. They compare the thesis pressure datum and alternative shear estimates with XFOIL. XFOIL is a numerical airfoil calculation. Local reference pressure and transition assumptions must be reconciled before quoting pointwise errors.

## Source and reproducibility

[Solver](src/airfoil.py) · [Base configuration](src/conf/config.yaml) · [Field statistics](field_statistics.csv) · [Evidence and SHA-256](evidence.csv) · [Result record](result.json)

Archive directory `giannakos/old/0012_0deg/ns/airfoil_pinn_ree6/naca`. Selected near sample `outputs/airfoil/inferencers/near_field_1.vtp`.

From this case’s `src/` directory, the historical entry point is `python airfoil.py`. Review the [runtime requirements](../../../docs/method.md) before launching. The saved results can be inspected without running the solver.

## Relevant literature

- [Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations](https://doi.org/10.1016/j.jcp.2018.10.045)
- [Pinned PhysicsNeMo Sym airfoil example, commit 0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c](https://github.com/NVIDIA/physicsnemo-sym/tree/0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c/examples/airfoil_pinn)
- [Aerodynamic characteristics of seven symmetrical airfoil sections through 180-degree angle of attack for use in aerodynamic analysis of vertical axis wind turbines](https://digital.library.unt.edu/ark:/67531/metadc1191254/)
