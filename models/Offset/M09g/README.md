# M09g · Ver2 D · guarded wall coordinate

[Study index](../../../README.md) · [Methods and limitations](../../../docs/method.md) · [All configurations](../../../results/matrix.csv)

## Why this case was run

Penalize excursions outside 30 ≤ y⁺ ≤ 300 with soft logarithmic residuals. The observed mean of 52.871 at 16,000 steps is inside this band. A shorter budget and ambiguous history prevent assigning the difference exclusively to the guard.

Comparison case · [M09u — Ver2 D · unguarded monitor baseline](../../../models/Offset/M09u/README.md)

## Implementation matrix

| Setting | M09u | M09g |
|---|---|---|
| Re (source setting) | 1,000,000 | 1,000,000 |
| Equations | Steady RANS, k–ε | Steady RANS, k–ε |
| Wall treatment | Unguarded y⁺ monitor series | Soft y⁺ bounds |
| Geometry | Legacy NACA implementation | Legacy NACA implementation |
| Architecture in source | 3 × fourier, 1 × fully_connected | 3 × fourier, 1 × fully_connected |
| Optimizer | adam | adam |
| Initial learning rate | 0.0001 | 0.0001 |
| Scheduler | tf_exponential_lr | tf_exponential_lr |
| Loss | sum | sum |
| Training limit in base YAML | 3000 | 3000 |
| Near / far batch | 7000 / 7000 | 7000 / 7000 |
| Field evidence | Constraint samples | Unversioned inference |

<details>
<summary>File-by-file differences</summary>

| Path relative to src | Change |
|---|---|
| airfoil_ke_wf.py | identical |
| conf/config.yaml | identical |
| custom_airfoil_geometry.py | identical |
| custom_k_ep_ls.py | identical |
| preflight_geometry.py | identical |
| wall_geometry.py | identical |

</details>

The comparison follows a research question. The source and base YAML describe the available implementation. Hydra overrides, restarts and the exact code used to write an unversioned field can differ.

## What the archive shows

The first boundary export gives **CD,p = 0.0623871** and **CL,p = -0.00588125** from pressure alone. Boundary speed RMS is 0.471729 U∞. At a wall-law sample, finite tangential speed is expected. Its physical interpretation depends on the offset.

[Wall-monitor samples](wall_history.csv) · The monitor step and the saved field step can differ. The shaded region is the chosen wall-law operating interval.

![Mean wall coordinate and reverse-flow fraction](../../../figures/wall.png)

The mean streamwise component changes from 0.972905 U∞ in the far sample to 0.640437 U∞ in the near sample. Near-field transverse RMS is 0.0670309 U∞. The near-sample mean k is 0.000641913 and mean ε is 0.00157224 in chord-based units. These are point statistics. A different sampling density changes their interpretation.

### Interpretation

The recorded minimum y⁺ at 16,000 steps is about 46.99. The separate boundary export still gives a large pressure drag of 0.06239. Admissibility of a wall coordinate and agreement of integrated pressure answer different questions, especially when timestamps differ.

### Near and far fields

![M09g velocity, pressure and available turbulence variables](fields.png)

Each panel uses the first and 99th percentiles of its own points. Color saturation preserves spatial detail. Use the table for magnitudes and the CSV for full extrema. White gaps indicate unsampled space.

| Field | Near mean | Near RMS | Far mean | Far RMS | Invalid values |
|---|---|---|---|---|---|
| u | 0.640437 | 0.716651 | 0.972905 | 0.987002 | 0 |
| v | 0.00887654 | 0.0670309 | 0.012277 | 0.0291249 | 0 |
| p | -0.184999 | 0.236748 | -0.156956 | 0.167563 | 0 |
| k | 0.000641913 | 0.0011737 | 3.17681e-05 | 0.000254848 | 0 |
| ep | 0.00157224 | 0.00378882 | 0.000122557 | 0.00152409 | 0 |

## Surface and force comparisons

![Surface diagnostic for M09g](surface.png)

[Surface samples](surface.csv) · The pressure ordinate is 2p* relative to the imposed outlet datum. An upstream pressure offset would shift the curve.

The friction ordinate is 2(uτ/U∞)². Squaring removes direction. It cannot establish the sign of shear in reversed flow.

![Pressure-only drag and lift in this Reynolds cohort](../../../figures/pressure_1000000.png)

The pressure-only plot uses the first archived nominal boundary of each eligible case. Compare pressure components within this chart. The historical totals below were recovered separately, with absolute lift to accommodate different lift signs.

![Historical total drag and absolute lift](../../../figures/history_1000000.png)

The dashed line is the historical Sandia/Eppler comparison value. The line is a numerical reference. Differences in budgets, surface extraction and transition limit comparisons.

### Ver1 comparison at the same nominal Reynolds number

![Original pressure curves with XFOIL](../../../figures/ver1_cp.png)

![Original shear estimates with XFOIL](../../../figures/ver1_cf.png)

The historical plots cover M02e, M03 and M06b only. They compare the thesis pressure datum and alternative shear estimates with XFOIL. XFOIL is a numerical airfoil calculation. Local reference pressure and transition assumptions must be reconciled before quoting pointwise errors.

## Source and reproducibility

[Solver](src/airfoil_ke_wf.py) · [Base configuration](src/conf/config.yaml) · [Field statistics](field_statistics.csv) · [Evidence and SHA-256](evidence.csv) · [Result record](result.json)

Archive directory `giannakos/old/ver2/D_yplus`. Selected near sample `network_checkpoint_ls_guarded/inferencers/near_field_1.vtp`.

From this case’s `src/` directory, the historical entry point is `python airfoil_ke_wf.py`. Review the [runtime requirements](../../../docs/method.md) before launching. The saved results can be inspected without running the solver.

## Relevant literature

- [Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations](https://doi.org/10.1016/j.jcp.2018.10.045)
- [Pinned PhysicsNeMo Sym airfoil example, commit 0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c](https://github.com/NVIDIA/physicsnemo-sym/tree/0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c/examples/airfoil_pinn)
- [The numerical computation of turbulent flows](https://doi.org/10.1016/0045-7825(74)90029-2)
- [Physics-informed neural networks for solving Reynolds-averaged Navier–Stokes equations](https://doi.org/10.1063/5.0095270)
- [PhysicsNeMo Sym — Two Equation Turbulent Channel](https://docs.nvidia.com/physicsnemo/25.11/physicsnemo-sym/user_guide/intermediate/two_equation_turbulent_channel.html)
- [Aerodynamic characteristics of seven symmetrical airfoil sections through 180-degree angle of attack for use in aerodynamic analysis of vertical axis wind turbines](https://digital.library.unt.edu/ark:/67531/metadc1191254/)
