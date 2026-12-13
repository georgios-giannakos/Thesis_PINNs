# M02c · Low Reynolds number · 1,000

[Study index](../../../README.md) · [Methods and limitations](../../../docs/method.md) · [All configurations](../../../results/matrix.csv)

## Why this case was run

Increase the relative importance of molecular diffusion. A steady two-dimensional solution can only be compared with a reference using compatible time averaging and flow conditions.

Comparison case · [M02b — Fixed section at Re 50,000 · longer run](../../../models/NS/M02b/README.md)

## Implementation matrix

| Setting | M02b | M02c |
|---|---|---|
| Re (source setting) | 50,000 | 1,000 |
| Equations | Steady NS | Steady NS |
| Wall treatment | No-slip, molecular viscosity | No-slip, molecular viscosity |
| Geometry | Legacy NACA implementation | Legacy NACA implementation |
| Architecture in source | 1 × fully_connected | 1 × fully_connected |
| Optimizer | adam | adam |
| Initial learning rate | inherited | inherited |
| Scheduler | tf_exponential_lr | tf_exponential_lr |
| Loss | sum | sum |
| Training limit in base YAML | 500000 | 500000 |
| Near / far batch | 7000 / 7000 | 7000 / 7000 |
| Field evidence | Unversioned inference | Unversioned inference |

<details>
<summary>File-by-file differences</summary>

| Path relative to src | Change |
|---|---|
| airfoil.py | modified |
| conf/config.yaml | identical |
| custom_airfoil_geometry.py | identical |

</details>

[Line-by-line changes to common files](changes.diff)

The comparison follows a research question. The source and base YAML describe the available implementation. Hydra overrides, restarts and the exact code used to write an unversioned field can differ.

## What the archive shows

The first boundary export gives **CD,p = 0.0336686** and **CL,p = 0.000388277** from pressure alone. Boundary speed RMS is 0.00104712 U∞. The no-slip target is zero. This measures velocity enforcement independently of the pressure integral.

The separate historical force record at step **205000** reports CD = 0.0763218, CL = 0.00114005, CD,p = 0.0338674 and CD,v = 0.0424544. The viscous share is 55.6255%. The archive associates these results by run name. The individual inference export may come from a different save.

Relative to the historical comparison value 0.12 (Kurtulus 2015, numerical, approximate), the signed drag difference is -36.40%. Transition state, numerical method and field provenance limit the interpretation of that difference.

The mean streamwise component changes from 1.00013 U∞ in the far sample to 0.955506 U∞ in the near sample. Near-field transverse RMS is 0.0657275 U∞. These are point statistics. A different sampling density changes their interpretation.

### Interpretation

Molecular shear contributes more than half of historical drag here, compared with about one third in M02b. This trend is consistent with the larger coefficient of the viscous term. The approximate low-Re comparison leaves the absolute discrepancy unresolved.

### Near and far fields

![M02c velocity, pressure and available turbulence variables](fields.png)

Each panel uses the first and 99th percentiles of its own points. Color saturation preserves spatial detail. Use the table for magnitudes and the CSV for full extrema. White gaps indicate unsampled space.

| Field | Near mean | Near RMS | Far mean | Far RMS | Invalid values |
|---|---|---|---|---|---|
| u | 0.955506 | 0.983425 | 1.00013 | 1.00379 | 0 |
| v | -0.000553584 | 0.0657275 | -3.53238e-05 | 0.0159634 | 0 |
| p | -0.0332073 | 0.0713006 | 0.00222568 | 0.0740522 | 0 |

[Training log samples](loss.csv) · 2,059 entries across 1 log files. The highest recorded step is 205300 with loss 4.295e-06. Resets and duplicate log lines are retained. The loss scales depend on the objective.

## Surface and force comparisons

![Surface diagnostic for M02c](surface.png)

[Surface samples](surface.csv) · The pressure ordinate is 2p* relative to the imposed outlet datum. An upstream pressure offset would shift the curve.

No signed Cf curve can be recovered from these boundary values alone. The export lacks the full wall-gradient tensor.

![Historical NS forces and reference values by Reynolds number](../../../figures/ns_sweep.png)

Each point has its own Reynolds number and reference. The plot describes a sweep. A shared physical ranking would require the same operating point.

## Source and reproducibility

[Solver](src/airfoil.py) · [Base configuration](src/conf/config.yaml) · [Field statistics](field_statistics.csv) · [Evidence and SHA-256](evidence.csv) · [Result record](result.json)

Archive directory `giannakos/old/0012_0deg/ns/ree3/naca`. Selected near sample `outputs/airfoil/inferencers/near_field_1.vtp`.

From this case’s `src/` directory, the historical entry point is `python airfoil.py`. Review the [runtime requirements](../../../docs/method.md) before launching. The saved results can be inspected without running the solver.

## Relevant literature

- [Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations](https://doi.org/10.1016/j.jcp.2018.10.045)
- [Pinned PhysicsNeMo Sym airfoil example, commit 0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c](https://github.com/NVIDIA/physicsnemo-sym/tree/0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c/examples/airfoil_pinn)
- [Aerodynamic characteristics of seven symmetrical airfoil sections through 180-degree angle of attack for use in aerodynamic analysis of vertical axis wind turbines](https://digital.library.unt.edu/ark:/67531/metadc1191254/)
