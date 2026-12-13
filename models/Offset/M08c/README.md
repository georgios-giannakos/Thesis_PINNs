# M08c · Ver2 C · projected envelope

[Study index](../../../README.md) · [Methods and limitations](../../../docs/method.md) · [All configurations](../../../results/matrix.csv)

## Why this case was run

Project to the airfoil envelope and check that the offset lands in the fluid. Resolving the direction of displacement leaves the local logarithmic-layer assumption to be tested.

Comparison case · [M08b — Ver2 B · reversed offset](../../../models/Offset/M08b/README.md)

## Implementation matrix

| Setting | M08b | M08c |
|---|---|---|
| Re (source setting) | 1,000,000 | 1,000,000 |
| Equations | Steady RANS, k–ε | Steady RANS, k–ε |
| Wall treatment | Reversed offset into solid | Wall law at displaced samples |
| Geometry | Legacy NACA implementation | Legacy NACA implementation |
| Architecture in source | 3 × fourier, 1 × fully_connected | 3 × fourier, 1 × fully_connected |
| Optimizer | adam | adam |
| Initial learning rate | 0.0001 | 0.0001 |
| Scheduler | tf_exponential_lr | tf_exponential_lr |
| Loss | sum | sum |
| Training limit in base YAML | 400000 | 3000 |
| Near / far batch | 7000 / 7000 | 7000 / 7000 |
| Field evidence | Unversioned inference | Unversioned inference |
| custom.stage | — | "initialize" |
| hydra.job.chdir | — | false |
| initialization_network_dir | — | "" |
| network_dir | "network_checkpoint" | "network_checkpoint_ls" |
| training.max_steps | 400000 | 3000 |

<details>
<summary>File-by-file differences</summary>

| Path relative to src | Change |
|---|---|
| airfoil_ke_wf.py | added |
| airfoil_ke_wf_B.py | absent |
| conf/config.yaml | modified |
| custom_airfoil_geometry.py | modified |
| custom_k_ep_ls.py | modified |
| preflight_geometry.py | added |
| wall_geometry.py | added |

</details>

[Line-by-line changes to common files](changes.diff)

The comparison follows a research question. The source and base YAML describe the available implementation. Hydra overrides, restarts and the exact code used to write an unversioned field can differ.

## What the archive shows

The first boundary export gives **CD,p = -6.32243e-05** and **CL,p = -6.90032e-06** from pressure alone. Boundary speed RMS is 0.00147717 U∞. At a wall-law sample, finite tangential speed is expected. Its physical interpretation depends on the offset.

The mean streamwise component changes from 0.994458 U∞ in the far sample to 0.87226 U∞ in the near sample. Near-field transverse RMS is 0.000702084 U∞. The near-sample mean k is 3.52622e-10 and mean ε is 1.24256e-09 in chord-based units. These are point statistics. A different sampling density changes their interpretation.

### Interpretation

The pressure drag changes sign relative to M08b and nearly vanishes. Improved geometry checks remove one source of error but leave the wall-law regime undetermined. The next diagnostic is the distribution of y⁺ at the actual sample locations.

### Near and far fields

![M08c velocity, pressure and available turbulence variables](fields.png)

Each panel uses the first and 99th percentiles of its own points. Color saturation preserves spatial detail. Use the table for magnitudes and the CSV for full extrema. White gaps indicate unsampled space.

| Field | Near mean | Near RMS | Far mean | Far RMS | Invalid values |
|---|---|---|---|---|---|
| u | 0.87226 | 0.947819 | 0.994458 | 1.01265 | 0 |
| v | 0.000464731 | 0.000702084 | 0.000369065 | 0.0147277 | 0 |
| p | -0.0014984 | 0.00150521 | 0.00569049 | 0.0170057 | 0 |
| k | 3.52622e-10 | 7.37223e-10 | 1.8685e-07 | 4.30926e-07 | 0 |
| ep | 1.24256e-09 | 3.9515e-09 | 1.16475e-08 | 7.7547e-08 | 0 |

[Training log samples](loss.csv) · 823 entries across 1 log files. The highest recorded step is 98200 with loss 0.01427. Resets and duplicate log lines are retained. The loss scales depend on the objective.

## Surface and force comparisons

![Surface diagnostic for M08c](surface.png)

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

Archive directory `giannakos/old/ver2/C_airfoil_ls_equilibrium`. Selected near sample `network_checkpoint_ls/inferencers/near_field_1.vtp`.

From this case’s `src/` directory, the historical entry point is `python airfoil_ke_wf.py`. Review the [runtime requirements](../../../docs/method.md) before launching. The saved results can be inspected without running the solver.

## Relevant literature

- [Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations](https://doi.org/10.1016/j.jcp.2018.10.045)
- [Pinned PhysicsNeMo Sym airfoil example, commit 0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c](https://github.com/NVIDIA/physicsnemo-sym/tree/0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c/examples/airfoil_pinn)
- [The numerical computation of turbulent flows](https://doi.org/10.1016/0045-7825(74)90029-2)
- [Physics-informed neural networks for solving Reynolds-averaged Navier–Stokes equations](https://doi.org/10.1063/5.0095270)
- [PhysicsNeMo Sym — Two Equation Turbulent Channel](https://docs.nvidia.com/physicsnemo/25.11/physicsnemo-sym/user_guide/intermediate/two_equation_turbulent_channel.html)
- [Aerodynamic characteristics of seven symmetrical airfoil sections through 180-degree angle of attack for use in aerodynamic analysis of vertical axis wind turbines](https://digital.library.unt.edu/ark:/67531/metadc1191254/)
