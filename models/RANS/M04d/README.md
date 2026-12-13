# M04d · Multiple incidence angles

[Study index](../../../README.md) · [Methods and limitations](../../../docs/method.md) · [All configurations](../../../results/matrix.csv)

## Why this case was run

Extend the angle parameter to 0–0.17 radians. The first exported member is the symmetric zero-angle control. A camber-line normal omits thickness slope, limiting interpretation of loads at other angles.

Comparison case · [M03 — Standard k–ε at one million](../../../models/RANS/M03/README.md)

## Implementation matrix

| Setting | M03 | M04d |
|---|---|---|
| Re (source setting) | 1,000,000 | 1,000,000 |
| Equations | Steady RANS, k–ε | Steady RANS, k–ε |
| Wall treatment | k–ε with physical wall constraints | k–ε with physical wall constraints |
| Geometry | Legacy NACA implementation | Legacy NACA implementation |
| Architecture in source | 4 × fully_connected | 4 × fully_connected |
| Optimizer | adam | adam |
| Initial learning rate | 1e-4 | 1e-4 |
| Scheduler | tf_exponential_lr | tf_exponential_lr |
| Loss | custom-aggregator | custom-aggregator |
| Training limit in base YAML | 400000 | 400000 |
| Near / far batch | 7000 / 6000 | 7000 / 6000 |
| Field evidence | Unversioned inference | Unversioned inference |

<details>
<summary>File-by-file differences</summary>

| Path relative to src | Change |
|---|---|
| airfoil_ke.py | modified |
| conf/config.yaml | identical |
| conf/loss/custom-aggregator.yaml | identical |
| custom_aggregator.py | identical |
| custom_airfoil_geometry.py | modified |
| custom_k_ep_ls.py | identical |

</details>

[Line-by-line changes to common files](changes.diff)

The comparison follows a research question. The source and base YAML describe the available implementation. Hydra overrides, restarts and the exact code used to write an unversioned field can differ.

## What the archive shows

The first boundary export gives **CD,p = 0.0104745** and **CL,p = -0.159568** from pressure alone. Boundary speed RMS is 0.00498997 U∞. The no-slip target is zero. This measures velocity enforcement independently of the pressure integral.

[Angle-by-angle field summary](../../../results/M04d_angles.csv) · The off-axis records are kept separate from the zero-incidence load comparison.

The mean streamwise component changes from 0.99984 U∞ in the far sample to 0.980258 U∞ in the near sample. Near-field transverse RMS is 0.0565328 U∞. The near-sample mean k is 0.000140923 and mean ε is 0.000100201 in chord-based units. These are point statistics. A different sampling density changes their interpretation.

### Interpretation

At zero incidence the pressure lift magnitude is about 0.160, compared with 0.00030 in M03. This baseline bias is large enough to compromise interpretation of the angle sweep. Subtracting the zero-angle result would hide the mismatch without resolving its origin.

### Near and far fields

![M04d velocity, pressure and available turbulence variables](fields.png)

Each panel uses the first and 99th percentiles of its own points. Color saturation preserves spatial detail. Use the table for magnitudes and the CSV for full extrema. White gaps indicate unsampled space.

| Field | Near mean | Near RMS | Far mean | Far RMS | Invalid values |
|---|---|---|---|---|---|
| u | 0.980258 | 1.00189 | 0.99984 | 1.00614 | 0 |
| v | 0.00345686 | 0.0565328 | 0.00174271 | 0.0240664 | 0 |
| p | -0.0222725 | 0.0596557 | -0.00144202 | 0.0184016 | 0 |
| k | 0.000140923 | 0.000187645 | 0.0126308 | 0.488063 | 0 |
| ep | 0.000100201 | 0.000100233 | 0.000100009 | 0.000100011 | 0 |

[Training log samples](loss.csv) · 2,315 entries across 1 log files. The highest recorded step is 230400 with loss 9.706e-05. Resets and duplicate log lines are retained. The loss scales depend on the objective.

## Surface and force comparisons

![Surface diagnostic for M04d](surface.png)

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

[Solver](src/airfoil_ke.py) · [Base configuration](src/conf/config.yaml) · [Field statistics](field_statistics.csv) · [Evidence and SHA-256](evidence.csv) · [Result record](result.json)

Archive directory `giannakos/old/0012_degs/k_e_test_degs`. Selected near sample `outputs/airfoil_ke/inferencers/near_field_1.vtp`.

From this case’s `src/` directory, the historical entry point is `python airfoil_ke.py`. Review the [runtime requirements](../../../docs/method.md) before launching. The saved results can be inspected without running the solver.

## Relevant literature

- [Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations](https://doi.org/10.1016/j.jcp.2018.10.045)
- [Pinned PhysicsNeMo Sym airfoil example, commit 0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c](https://github.com/NVIDIA/physicsnemo-sym/tree/0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c/examples/airfoil_pinn)
- [The numerical computation of turbulent flows](https://doi.org/10.1016/0045-7825(74)90029-2)
- [Physics-informed neural networks for solving Reynolds-averaged Navier–Stokes equations](https://doi.org/10.1063/5.0095270)
- [Aerodynamic characteristics of seven symmetrical airfoil sections through 180-degree angle of attack for use in aerodynamic analysis of vertical axis wind turbines](https://digital.library.unt.edu/ark:/67531/metadc1191254/)
