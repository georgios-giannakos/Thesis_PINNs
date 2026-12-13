# M11 · Ver4 · gradient-based loss weighting

[Study index](../../../README.md) · [Methods and limitations](../../../docs/method.md) · [All configurations](../../../results/matrix.csv)

## Why this case was run

Test whether adaptive loss balancing can improve enforcement across objectives. At 2,000 monitor steps mean y⁺ is 1.0156 and 33.98% show reverse flow. This short run cannot establish the eventual quality of the weighting algorithm.

Comparison case · [M10 — Ver3 · dynamic wall sampling](../../../models/Offset/M10/README.md)

## Implementation matrix

| Setting | M10 | M11 |
|---|---|---|
| Re (source setting) | 1,000,000 | 1,000,000 |
| Equations | Steady RANS, k–ε | Steady RANS, k–ε |
| Wall treatment | Wall law at displaced samples | Wall law at displaced samples |
| Geometry | Legacy NACA implementation | Legacy NACA implementation |
| Architecture in source | 3 × fourier, 1 × fully_connected | 3 × fourier, 1 × fully_connected |
| Optimizer | adam | adam |
| Initial learning rate | 0.0001 | 0.0001 |
| Scheduler | tf_exponential_lr | tf_exponential_lr |
| Loss | sum | lr_annealing |
| Training limit in base YAML | 3000 | 3000 |
| Near / far batch | 7000 / 7000 | 7000 / 7000 |
| Field evidence | Constraint samples | Constraint samples |
| defaults | ["physicsnemo_default", {"arch": ["fourier", "fully_connected"]}, {"optimizer": "adam"}, {"scheduler": "tf_exponential_lr"}, {"loss": "sum"}, "_self_"] | ["physicsnemo_default", {"arch": ["fourier", "fully_connected"]}, {"optimizer": "adam"}, {"scheduler": "tf_exponential_lr"}, {"loss": "lr_annealing"}, "_self_"] |
| loss.alpha | — | 0.01 |
| loss.eps | — | 1e-08 |
| loss.ref_key | — | null |
| loss.update_freq | — | 100 |
| network_dir | "network_checkpoint_ls_v2" | "network_checkpoint_version4" |

<details>
<summary>File-by-file differences</summary>

| Path relative to src | Change |
|---|---|
| airfoil_ke_wf.py | modified |
| conf/config.yaml | modified |
| custom_airfoil_geometry.py | identical |
| custom_k_ep_ls.py | identical |
| dynamic_sampling.py | identical |
| preflight_v2.py | identical |
| preflight_v4.py | added |
| wall_geometry.py | identical |
| wall_laws.py | identical |

</details>

[Line-by-line changes to common files](changes.diff)

The comparison follows a research question. The source and base YAML describe the available implementation. Hydra overrides, restarts and the exact code used to write an unversioned field can differ.

## What the archive shows

[Wall-monitor samples](wall_history.csv) · The monitor step and the saved field step can differ. The shaded region is the chosen wall-law operating interval.

![Mean wall coordinate and reverse-flow fraction](../../../figures/wall.png)

The mean streamwise component changes from 0.837166 U∞ in the far sample to 0.406844 U∞ in the near sample. Near-field transverse RMS is 0.00402482 U∞. The near-sample mean k is 1.09198e-06 and mean ε is 3.06508e-07 in chord-based units. These are point statistics. A different sampling density changes their interpretation.

### Interpretation

The mean wall coordinate exceeds the M10 reading but remains far below 30. The reverse-flow fraction stays near one third. The unequal observation windows leave open whether the change in gradient weighting has a lasting effect.

### Near and far fields

![M11 velocity, pressure and available turbulence variables](fields.png)

Each panel uses the first and 99th percentiles of its own points. Color saturation preserves spatial detail. Use the table for magnitudes and the CSV for full extrema. White gaps indicate unsampled space.

| Field | Near mean | Near RMS | Far mean | Far RMS | Invalid values |
|---|---|---|---|---|---|
| u | 0.406844 | 0.462208 | 0.837166 | 0.872693 | 0 |
| v | -1.245e-05 | 0.00402482 | 0.000696678 | 0.0052507 | 0 |
| p | 0.000595583 | 0.000805574 | -0.00321507 | 0.0132521 | 0 |
| k | 1.09198e-06 | 1.09482e-06 | 1.18946e-06 | 1.21461e-06 | 0 |
| ep | 3.06508e-07 | 3.13321e-07 | 4.30157e-07 | 5.2935e-07 | 0 |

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

Archive directory `giannakos/old/ver4`. Selected near sample `network_checkpoint_version4/constraints/interior_near_field.vtp`.

From this case’s `src/` directory, the historical entry point is `python airfoil_ke_wf.py`. Review the [runtime requirements](../../../docs/method.md) before launching. The saved results can be inspected without running the solver.

## Relevant literature

- [Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations](https://doi.org/10.1016/j.jcp.2018.10.045)
- [Pinned PhysicsNeMo Sym airfoil example, commit 0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c](https://github.com/NVIDIA/physicsnemo-sym/tree/0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c/examples/airfoil_pinn)
- [The numerical computation of turbulent flows](https://doi.org/10.1016/0045-7825(74)90029-2)
- [Physics-informed neural networks for solving Reynolds-averaged Navier–Stokes equations](https://doi.org/10.1063/5.0095270)
- [PhysicsNeMo Sym — Two Equation Turbulent Channel](https://docs.nvidia.com/physicsnemo/25.11/physicsnemo-sym/user_guide/intermediate/two_equation_turbulent_channel.html)
- [Understanding and Mitigating Gradient Flow Pathologies in Physics-Informed Neural Networks](https://doi.org/10.1137/20M1318043)
- [Aerodynamic characteristics of seven symmetrical airfoil sections through 180-degree angle of attack for use in aerodynamic analysis of vertical axis wind turbines](https://digital.library.unt.edu/ark:/67531/metadc1191254/)
