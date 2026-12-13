# M02f · Ambiguous ree4 archive

[Study index](../../../README.md) · [Methods and limitations](../../../docs/method.md) · [All configurations](../../../results/matrix.csv)

## Why this case was run

Check whether the saved sweep actually changes viscosity. The folder suggests 10⁴ while the source sets 10⁶. The unresolved run identity excludes this case from Reynolds-based ranking.

Comparison case · [M02e — Reynolds sweep · one million](../../../models/NS/M02e/README.md)

## Implementation matrix

| Setting | M02e | M02f |
|---|---|---|
| Re (source setting) | 1,000,000 | Unresolved (source 10⁶, folder ree4) |
| Equations | Steady NS | Steady NS |
| Wall treatment | No-slip, molecular viscosity | No-slip, molecular viscosity |
| Geometry | Legacy NACA implementation | Legacy NACA implementation |
| Architecture in source | 1 × fully_connected | 1 × fully_connected |
| Optimizer | adam | adam |
| Initial learning rate | inherited | inherited |
| Scheduler | tf_exponential_lr | tf_exponential_lr |
| Loss | sum | sum |
| Training limit in base YAML | 200000 | 500000 |
| Near / far batch | 7000 / 7000 | 7000 / 7000 |
| Field evidence | Unversioned inference | Unversioned inference |
| training.max_steps | 200000 | 500000 |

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

The first boundary export gives **CD,p = 0.00166205** and **CL,p = 0.00784673** from pressure alone. Boundary speed RMS is 0.000525031 U∞. The no-slip target is zero. This measures velocity enforcement independently of the pressure integral.

The mean streamwise component changes from 1.00012 U∞ in the far sample to 1.0143 U∞ in the near sample. Near-field transverse RMS is 0.0542541 U∞. These are point statistics. A different sampling density changes their interpretation.

### Interpretation

The pressure lift magnitude is roughly twice that of M02e, despite smaller wall speed RMS. This observation is independent of the disputed Reynolds label. A viscosity-dependent traction estimate would inherit that ambiguity.

### Near and far fields

![M02f velocity, pressure and available turbulence variables](fields.png)

Each panel uses the first and 99th percentiles of its own points. Color saturation preserves spatial detail. Use the table for magnitudes and the CSV for full extrema. White gaps indicate unsampled space.

| Field | Near mean | Near RMS | Far mean | Far RMS | Invalid values |
|---|---|---|---|---|---|
| u | 1.0143 | 1.01814 | 1.00012 | 1.00157 | 0 |
| v | -0.000645931 | 0.0542541 | -7.096e-05 | 0.011679 | 0 |
| p | -0.0214948 | 0.0552179 | -0.00124809 | 0.0254794 | 0 |

[Training log samples](loss.csv) · 2,023 entries across 1 log files. The highest recorded step is 200600 with loss 1.102e-05. Resets and duplicate log lines are retained. The loss scales depend on the objective.

## Surface and force comparisons

![Surface diagnostic for M02f](surface.png)

[Surface samples](surface.csv) · The pressure ordinate is 2p* relative to the imposed outlet datum. An upstream pressure offset would shift the curve.

No signed Cf curve can be recovered from these boundary values alone. The export lacks the full wall-gradient tensor.

The folder and source disagree on Reynolds number. Only the local surface diagnostic is reported. A matched reference needs a verified launch configuration.

## Source and reproducibility

[Solver](src/airfoil.py) · [Base configuration](src/conf/config.yaml) · [Field statistics](field_statistics.csv) · [Evidence and SHA-256](evidence.csv) · [Result record](result.json)

Archive directory `giannakos/old/0012_0deg/ns/ree4/naca`. Selected near sample `outputs/airfoil/inferencers/near_field_1.vtp`.

From this case’s `src/` directory, the historical entry point is `python airfoil.py`. Review the [runtime requirements](../../../docs/method.md) before launching. The saved results can be inspected without running the solver.

## Relevant literature

- [Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations](https://doi.org/10.1016/j.jcp.2018.10.045)
- [Pinned PhysicsNeMo Sym airfoil example, commit 0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c](https://github.com/NVIDIA/physicsnemo-sym/tree/0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c/examples/airfoil_pinn)
- [Aerodynamic characteristics of seven symmetrical airfoil sections through 180-degree angle of attack for use in aerodynamic analysis of vertical axis wind turbines](https://digital.library.unt.edu/ark:/67531/metadc1191254/)
