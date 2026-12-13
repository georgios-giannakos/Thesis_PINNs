# M04a · Boundary-weight trial

[Study index](../../../README.md) · [Methods and limitations](../../../docs/method.md) · [All configurations](../../../results/matrix.csv)

## Why this case was run

Strengthen velocity and turbulence constraints to test sensitivity to inlet and outer targets. Larger weights cannot make an unreachable target attainable. The separate adaptive prototype has no verified execution in this case.

Comparison case · [M03 — Standard k–ε at one million](../../../models/RANS/M03/README.md)

## Implementation matrix

| Setting | M03 | M04a |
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
| custom_airfoil_geometry.py | identical |
| custom_k_ep_ls.py | identical |

</details>

[Line-by-line changes to common files](changes.diff)

The comparison follows a research question. The source and base YAML describe the available implementation. Hydra overrides, restarts and the exact code used to write an unversioned field can differ.

## What the archive shows

The first boundary export gives **CD,p = 0.0025405** and **CL,p = 0.0120238** from pressure alone. Boundary speed RMS is 0.00110241 U∞. The no-slip target is zero. This measures velocity enforcement independently of the pressure integral.

The separate historical force record at step **306000** reports CD = 0.00263559, CL = -0.0119913, CD,p = 0.00255821 and CD,v = 7.73796e-05. The viscous share is 2.93595%. The archive associates these results by run name. The individual inference export may come from a different save.

Relative to the historical comparison value 0.0065 (Sandia Table 2, Eppler), the signed drag difference is -59.45%. Transition state, numerical method and field provenance limit the interpretation of that difference.

The mean streamwise component changes from 0.996492 U∞ in the far sample to 0.963819 U∞ in the near sample. Near-field transverse RMS is 0.0302218 U∞. The near-sample mean k is 0.000105754 and mean ε is 0.000113206 in chord-based units. These are point statistics. A different sampling density changes their interpretation.

### Interpretation

Compared with M03 the historical pressure contribution more than halves, while absolute lift increases by over an order of magnitude. The larger boundary penalties fail the symmetry check. Checking attainability of the turbulence targets is more informative here than further increasing their weights.

### Near and far fields

![M04a velocity, pressure and available turbulence variables](fields.png)

Each panel uses the first and 99th percentiles of its own points. Color saturation preserves spatial detail. Use the table for magnitudes and the CSV for full extrema. White gaps indicate unsampled space.

| Field | Near mean | Near RMS | Far mean | Far RMS | Invalid values |
|---|---|---|---|---|---|
| u | 0.963819 | 0.990972 | 0.996492 | 1.00379 | 0 |
| v | 0.00084662 | 0.0302218 | 0.000721097 | 0.00864589 | 0 |
| p | -0.0138026 | 0.0253071 | 0.00344611 | 0.0642336 | 0 |
| k | 0.000105754 | 0.000110851 | 0.00010055 | 0.00010085 | 0 |
| ep | 0.000113206 | 0.000146846 | 0.000105703 | 0.000133536 | 0 |

[Training log samples](loss.csv) · 3,077 entries across 1 log files. The highest recorded step is 306600 with loss 0.002436. Resets and duplicate log lines are retained. The loss scales depend on the objective.

## Surface and force comparisons

![Surface diagnostic for M04a](surface.png)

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

Archive directory `giannakos/old/0012_0deg/ke/bad/k_e_test`. Selected near sample `outputs/airfoil_ke/inferencers/near_field_1.vtp`.

From this case’s `src/` directory, the historical entry point is `python airfoil_ke.py`. Review the [runtime requirements](../../../docs/method.md) before launching. The saved results can be inspected without running the solver.

## Relevant literature

- [Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations](https://doi.org/10.1016/j.jcp.2018.10.045)
- [Pinned PhysicsNeMo Sym airfoil example, commit 0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c](https://github.com/NVIDIA/physicsnemo-sym/tree/0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c/examples/airfoil_pinn)
- [The numerical computation of turbulent flows](https://doi.org/10.1016/0045-7825(74)90029-2)
- [Physics-informed neural networks for solving Reynolds-averaged Navier–Stokes equations](https://doi.org/10.1063/5.0095270)
- [Understanding and Mitigating Gradient Flow Pathologies in Physics-Informed Neural Networks](https://doi.org/10.1137/20M1318043)
- [Aerodynamic characteristics of seven symmetrical airfoil sections through 180-degree angle of attack for use in aerodynamic analysis of vertical axis wind turbines](https://digital.library.unt.edu/ark:/67531/metadc1191254/)
