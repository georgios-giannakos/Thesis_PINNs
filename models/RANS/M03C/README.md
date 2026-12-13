# M03C · Corrected Ver1 · legacy geometry

[Study index](../../../README.md) · [Methods and limitations](../../../docs/method.md) · [All configurations](../../../results/matrix.csv)

## Why this case was run

Revisit the k–ε equations and positivity treatment. The seven nominally identical exports reveal a separate geometry problem. Between 7 and 15 of 512 boundary points per set lie inside the solid at tolerance 10⁻⁵. Sample-mean near-field νₜ/ν ranges from 958.5 to 995.0. The exact generating revision and training step remain unresolved.

Comparison case · [M03 — Standard k–ε at one million](../../../models/RANS/M03/README.md)

## Implementation matrix

| Setting | M03 | M03C |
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
| airfoil_ke.py | absent |
| airfoil_ke_corrected.py | added |
| conf/config.yaml | modified |
| conf/loss/custom-aggregator.yaml | identical |
| custom_aggregator.py | identical |
| custom_airfoil_geometry.py | absent |
| custom_airfoil_geometry_corrected.py | added |
| custom_k_ep_corrected.py | added |
| custom_k_ep_ls.py | absent |

</details>

[Line-by-line changes to common files](changes.diff)

The comparison follows a research question. The source and base YAML describe the available implementation. Hydra overrides, restarts and the exact code used to write an unversioned field can differ.

## What the archive shows

The first boundary export gives **CD,p = 0.00223825** and **CL,p = 0.0107546** from pressure alone. Boundary speed RMS is 0.00126733 U∞. The no-slip target is zero. This measures velocity enforcement independently of the pressure integral.

[All seven spatial samples](../../../results/M03C.csv) · These sets share one nominal operating condition. Their range describes spatial sampling sensitivity. The geometry discrepancy requires re-export on a verified surface before integrating shear.

The mean streamwise component changes from 1.00243 U∞ in the far sample to 1.00266 U∞ in the near sample. Near-field transverse RMS is 0.0504338 U∞. The near-sample mean k is 2.42054e-05 and mean ε is 1.54526e-07 in chord-based units. These are point statistics. A different sampling density changes their interpretation.

### Interpretation

The pressure lift magnitude rises from about 0.00030 in M03 to 0.01075 in the first corrected export. The signed-distance failures give a concrete reason to distrust the integration contour. They do not quantify the separate effect of the revised transport equations.

### Near and far fields

![M03C velocity, pressure and available turbulence variables](fields.png)

Each panel uses the first and 99th percentiles of its own points. Color saturation preserves spatial detail. Use the table for magnitudes and the CSV for full extrema. White gaps indicate unsampled space.

| Field | Near mean | Near RMS | Far mean | Far RMS | Invalid values |
|---|---|---|---|---|---|
| u | 1.00266 | 1.01318 | 1.00243 | 1.00459 | 0 |
| v | -0.000422349 | 0.0504338 | -1.15245e-05 | 0.00406507 | 0 |
| p | -0.0156828 | 0.0501976 | 0.00197925 | 0.0064615 | 0 |
| k | 2.42054e-05 | 3.06962e-05 | 2.66623e-05 | 3.02306e-05 | 0 |
| ep | 1.54526e-07 | 2.10318e-07 | 5.63937e-08 | 1.4858e-07 | 0 |

[Training log samples](loss.csv) · 4,001 entries across 1 log files. The highest recorded step is 400000 with loss 6.358e-05. Resets and duplicate log lines are retained. The loss scales depend on the objective.

## Surface and force comparisons

![Surface diagnostic for M03C](surface.png)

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

[Solver](src/airfoil_ke_corrected.py) · [Base configuration](src/conf/config.yaml) · [Field statistics](field_statistics.csv) · [Evidence and SHA-256](evidence.csv) · [Result record](result.json)

Archive directory `giannakos/old/k_e_std_correct/PINNs_corrected/models/Ver1/k-epsilon`. Selected near sample `outputs/airfoil_ke_corrected/inferencers/near_field_1.vtp`.

From this case’s `src/` directory, the historical entry point is `python airfoil_ke_corrected.py`. Review the [runtime requirements](../../../docs/method.md) before launching. The saved results can be inspected without running the solver.

## Relevant literature

- [Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations](https://doi.org/10.1016/j.jcp.2018.10.045)
- [Pinned PhysicsNeMo Sym airfoil example, commit 0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c](https://github.com/NVIDIA/physicsnemo-sym/tree/0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c/examples/airfoil_pinn)
- [The numerical computation of turbulent flows](https://doi.org/10.1016/0045-7825(74)90029-2)
- [Physics-informed neural networks for solving Reynolds-averaged Navier–Stokes equations](https://doi.org/10.1063/5.0095270)
- [Aerodynamic characteristics of seven symmetrical airfoil sections through 180-degree angle of attack for use in aerodynamic analysis of vertical axis wind turbines](https://digital.library.unt.edu/ark:/67531/metadc1191254/)
