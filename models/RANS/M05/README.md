# M05 · Coupled turbulence network at ten million

[Study index](../../../README.md) · [Methods and limitations](../../../docs/method.md) · [All configurations](../../../results/matrix.csv)

## Why this case was run

Group velocity with pressure and k with ε while increasing Reynolds number to 10⁷. The thinner layer and changed network coupling both affect the solution.

Comparison case · [M03 — Standard k–ε at one million](../../../models/RANS/M03/README.md)

## Implementation matrix

| Setting | M03 | M05 |
|---|---|---|
| Re (source setting) | 1,000,000 | 10,000,000 |
| Equations | Steady RANS, k–ε | Steady RANS, k–ε |
| Wall treatment | k–ε with physical wall constraints | k–ε with physical wall constraints |
| Geometry | Legacy NACA implementation | Legacy NACA implementation |
| Architecture in source | 4 × fully_connected | 2 × fully_connected |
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
| custom_airfoil_geometry.py | identical |
| custom_k_ep_ls.py | identical |

</details>

[Line-by-line changes to common files](changes.diff)

The comparison follows a research question. The source and base YAML describe the available implementation. Hydra overrides, restarts and the exact code used to write an unversioned field can differ.

## What the archive shows

The first boundary export gives **CD,p = 0.0107782** and **CL,p = 0.00719687** from pressure alone. Boundary speed RMS is 0.00138308 U∞. The no-slip target is zero. This measures velocity enforcement independently of the pressure integral.

The separate historical force record at step **150000** reports CD = 0.0107227, CL = -0.00711203, CD,p = 0.0107122 and CD,v = 1.05169e-05. The viscous share is 0.0980804%. The archive associates these results by run name. The individual inference export may come from a different save.

Relative to the historical comparison value 0.0054 (Sandia Table 2, Eppler), the signed drag difference is +98.57%. Transition state, numerical method and field provenance limit the interpretation of that difference.

The mean streamwise component changes from 0.999935 U∞ in the far sample to 1.00258 U∞ in the near sample. Near-field transverse RMS is 0.0554745 U∞. The near-sample mean k is 0.00165631 and mean ε is 0.00282349 in chord-based units. These are point statistics. A different sampling density changes their interpretation.

### Interpretation

The same-Re molecular case M02g undershoots the drag reference while this case overshoots it. Nearly the entire increase is in pressure drag. Network coupling, closure and training budget change together, so the comparison cannot identify a single cause.

### Near and far fields

![M05 velocity, pressure and available turbulence variables](fields.png)

Each panel uses the first and 99th percentiles of its own points. Color saturation preserves spatial detail. Use the table for magnitudes and the CSV for full extrema. White gaps indicate unsampled space.

| Field | Near mean | Near RMS | Far mean | Far RMS | Invalid values |
|---|---|---|---|---|---|
| u | 1.00258 | 1.01251 | 0.999935 | 1.00158 | 0 |
| v | -0.00065083 | 0.0554745 | -8.54087e-05 | 0.0124536 | 0 |
| p | -0.0259646 | 0.0577204 | -0.00249999 | 0.0234026 | 0 |
| k | 0.00165631 | 0.00277882 | 0.000312334 | 0.000918551 | 0 |
| ep | 0.00282349 | 0.0143926 | 0.000294742 | 0.0033052 | 0 |

[Training log samples](loss.csv) · 1,506 entries across 1 log files. The highest recorded step is 150500 with loss 7.152e-05. Resets and duplicate log lines are retained. The loss scales depend on the objective.

## Surface and force comparisons

![Surface diagnostic for M05](surface.png)

[Surface samples](surface.csv) · The pressure ordinate is 2p* relative to the imposed outlet datum. An upstream pressure offset would shift the curve.

No signed Cf curve can be recovered from these boundary values alone. The export lacks the full wall-gradient tensor.

![Pressure-only drag and lift in this Reynolds cohort](../../../figures/pressure_10000000.png)

The pressure-only plot uses the first archived nominal boundary of each eligible case. Compare pressure components within this chart. The historical totals below were recovered separately, with absolute lift to accommodate different lift signs.

![Historical total drag and absolute lift](../../../figures/history_10000000.png)

The dashed line is the historical Sandia/Eppler comparison value. The line is a numerical reference. Differences in budgets, surface extraction and transition limit comparisons.

## Source and reproducibility

[Solver](src/airfoil_ke.py) · [Base configuration](src/conf/config.yaml) · [Field statistics](field_statistics.csv) · [Evidence and SHA-256](evidence.csv) · [Result record](result.json)

Archive directory `giannakos/old/0012_0deg/ke/k_e_ree7`. Selected near sample `outputs/airfoil_ke/inferencers/near_field_1.vtp`.

From this case’s `src/` directory, the historical entry point is `python airfoil_ke.py`. Review the [runtime requirements](../../../docs/method.md) before launching. The saved results can be inspected without running the solver.

## Relevant literature

- [Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations](https://doi.org/10.1016/j.jcp.2018.10.045)
- [Pinned PhysicsNeMo Sym airfoil example, commit 0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c](https://github.com/NVIDIA/physicsnemo-sym/tree/0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c/examples/airfoil_pinn)
- [The numerical computation of turbulent flows](https://doi.org/10.1016/0045-7825(74)90029-2)
- [Physics-informed neural networks for solving Reynolds-averaged Navier–Stokes equations](https://doi.org/10.1063/5.0095270)
- [Aerodynamic characteristics of seven symmetrical airfoil sections through 180-degree angle of attack for use in aerodynamic analysis of vertical axis wind turbines](https://digital.library.unt.edu/ark:/67531/metadc1191254/)
