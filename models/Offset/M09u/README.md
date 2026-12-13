# M09u · Ver2 D · unguarded monitor baseline

[Study index](../../../README.md) · [Methods and limitations](../../../docs/method.md) · [All configurations](../../../results/matrix.csv)

## Why this case was run

Measure whether the prescribed offset places samples in the intended wall-law regime. At 132,000 monitor steps mean y⁺ is 29.113 and the archived points fall below the target lower bound of 30. The current D source describes the later guarded implementation, so the exact historical switch remains unverified.

Comparison case · [M08c — Ver2 C · projected envelope](../../../models/Offset/M08c/README.md)

## Implementation matrix

| Setting | M08c | M09u |
|---|---|---|
| Re (source setting) | 1,000,000 | 1,000,000 |
| Equations | Steady RANS, k–ε | Steady RANS, k–ε |
| Wall treatment | Wall law at displaced samples | Unguarded y⁺ monitor series |
| Geometry | Legacy NACA implementation | Legacy NACA implementation |
| Architecture in source | 3 × fourier, 1 × fully_connected | 3 × fourier, 1 × fully_connected |
| Optimizer | adam | adam |
| Initial learning rate | 0.0001 | 0.0001 |
| Scheduler | tf_exponential_lr | tf_exponential_lr |
| Loss | sum | sum |
| Training limit in base YAML | 3000 | 3000 |
| Near / far batch | 7000 / 7000 | 7000 / 7000 |
| Field evidence | Unversioned inference | Constraint samples |
| arch.fourier.frequencies | — | ["axis", [0.0, 0.25, 0.5, 1.0, 2.0]] |
| arch.fourier.frequencies_params | — | ["axis", [0.0, 0.25, 0.5, 1.0, 2.0]] |
| arch.fourier.layer_size | — | 512 |
| arch.fourier.nr_layers | — | 6 |
| arch.fully_connected.layer_size | — | 512 |
| arch.fully_connected.nr_layers | — | 6 |
| save_filetypes | "vtk,npz,vtp" | "vtp" |

<details>
<summary>File-by-file differences</summary>

| Path relative to src | Change |
|---|---|
| airfoil_ke_wf.py | modified |
| conf/config.yaml | modified |
| custom_airfoil_geometry.py | identical |
| custom_k_ep_ls.py | modified |
| preflight_geometry.py | identical |
| wall_geometry.py | identical |

</details>

[Line-by-line changes to common files](changes.diff)

The comparison follows a research question. The source and base YAML describe the available implementation. Hydra overrides, restarts and the exact code used to write an unversioned field can differ.

## What the archive shows

[Wall-monitor samples](wall_history.csv) · The monitor step and the saved field step can differ. The shaded region is the chosen wall-law operating interval.

![Mean wall coordinate and reverse-flow fraction](../../../figures/wall.png)

The mean streamwise component changes from 0.934765 U∞ in the far sample to 0.517738 U∞ in the near sample. Near-field transverse RMS is 0.0464741 U∞. The near-sample mean k is 3.61434e-05 and mean ε is 4.98614e-05 in chord-based units. These are point statistics. A different sampling density changes their interpretation.

### Interpretation

A mean near the lower limit can conceal an entire set below it. The recorded distribution motivates the guard in M09g. Without an exported surface the monitor cannot establish whether the observed wall regime yields credible forces.

### Near and far fields

![M09u velocity, pressure and available turbulence variables](fields.png)

Each panel uses the first and 99th percentiles of its own points. Color saturation preserves spatial detail. Use the table for magnitudes and the CSV for full extrema. White gaps indicate unsampled space.

| Field | Near mean | Near RMS | Far mean | Far RMS | Invalid values |
|---|---|---|---|---|---|
| u | 0.517738 | 0.532744 | 0.934765 | 0.945595 | 0 |
| v | 0.00335272 | 0.0464741 | -0.0032931 | 0.0311178 | 0 |
| p | 0.0369121 | 0.0524107 | 0.0295644 | 0.0475906 | 0 |
| k | 3.61434e-05 | 9.39149e-05 | 1.81527e-06 | 1.2553e-05 | 0 |
| ep | 4.98614e-05 | 0.000270944 | 1.09255e-06 | 1.22346e-05 | 0 |

## Surface and force comparisons

The saved arrays lack a usable paired pressure and shear surface. The following comparisons provide context from related cases. This case contributes no inferred load to those charts.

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

Archive directory `giannakos/old/ver2/D_yplus`. Selected near sample `network_checkpoint_ls/constraints/interior_near_field.vtp`.

From this case’s `src/` directory, the historical entry point is `python airfoil_ke_wf.py`. Review the [runtime requirements](../../../docs/method.md) before launching. The saved results can be inspected without running the solver.

## Relevant literature

- [Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations](https://doi.org/10.1016/j.jcp.2018.10.045)
- [Pinned PhysicsNeMo Sym airfoil example, commit 0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c](https://github.com/NVIDIA/physicsnemo-sym/tree/0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c/examples/airfoil_pinn)
- [The numerical computation of turbulent flows](https://doi.org/10.1016/0045-7825(74)90029-2)
- [Physics-informed neural networks for solving Reynolds-averaged Navier–Stokes equations](https://doi.org/10.1063/5.0095270)
- [PhysicsNeMo Sym — Two Equation Turbulent Channel](https://docs.nvidia.com/physicsnemo/25.11/physicsnemo-sym/user_guide/intermediate/two_equation_turbulent_channel.html)
- [Aerodynamic characteristics of seven symmetrical airfoil sections through 180-degree angle of attack for use in aerodynamic analysis of vertical axis wind turbines](https://digital.library.unt.edu/ark:/67531/metadc1191254/)
