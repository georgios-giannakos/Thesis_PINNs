# M10 · Ver3 · dynamic wall sampling

[Study index](../../../README.md) · [Methods and limitations](../../../docs/method.md) · [All configurations](../../../results/matrix.csv)

## Why this case was run

Reassess the offset law with dynamic samples and wall-flow monitors. At 35,000 steps mean y⁺ is 0.1023 and 33.20% of samples show reverse flow. Both observations challenge equilibrium log-law use at that snapshot.

Comparison case · [M09g — Ver2 D · guarded wall coordinate](../../../models/Offset/M09g/README.md)

## Implementation matrix

| Setting | M09g | M10 |
|---|---|---|
| Re (source setting) | 1,000,000 | 1,000,000 |
| Equations | Steady RANS, k–ε | Steady RANS, k–ε |
| Wall treatment | Soft y⁺ bounds | Wall law at displaced samples |
| Geometry | Legacy NACA implementation | Legacy NACA implementation |
| Architecture in source | 3 × fourier, 1 × fully_connected | 3 × fourier, 1 × fully_connected |
| Optimizer | adam | adam |
| Initial learning rate | 0.0001 | 0.0001 |
| Scheduler | tf_exponential_lr | tf_exponential_lr |
| Loss | sum | sum |
| Training limit in base YAML | 3000 | 3000 |
| Near / far batch | 7000 / 7000 | 7000 / 7000 |
| Field evidence | Unversioned inference | Constraint samples |
| custom.inference_sets | — | 7 |
| custom.preflight_only | — | false |
| custom.resample_interval_steps | — | 1000 |
| custom.yplus_max | — | 300.0 |
| custom.yplus_min | — | 30.0 |
| network_dir | "network_checkpoint_ls" | "network_checkpoint_ls_v2" |

<details>
<summary>File-by-file differences</summary>

| Path relative to src | Change |
|---|---|
| airfoil_ke_wf.py | modified |
| conf/config.yaml | modified |
| custom_airfoil_geometry.py | modified |
| custom_k_ep_ls.py | modified |
| dynamic_sampling.py | added |
| preflight_geometry.py | absent |
| preflight_v2.py | added |
| wall_geometry.py | modified |
| wall_laws.py | added |

</details>

[Line-by-line changes to common files](changes.diff)

The comparison follows a research question. The source and base YAML describe the available implementation. Hydra overrides, restarts and the exact code used to write an unversioned field can differ.

## What the archive shows

[Wall-monitor samples](wall_history.csv) · The monitor step and the saved field step can differ. The shaded region is the chosen wall-law operating interval.

![Mean wall coordinate and reverse-flow fraction](../../../figures/wall.png)

The mean streamwise component changes from 0.942346 U∞ in the far sample to 0.426141 U∞ in the near sample. Near-field transverse RMS is 0.0136238 U∞. The near-sample mean k is 1.4906e-08 and mean ε is 2.37141e-08 in chord-based units. These are point statistics. A different sampling density changes their interpretation.

### Interpretation

The measured wall coordinate is far below the lower log-layer threshold. Frequent reversal further weakens the equilibrium assumption. The dynamic offset requires checking against local velocity and wall-normal direction before treating its shear as a drag measurement.

### Near and far fields

![M10 velocity, pressure and available turbulence variables](fields.png)

Each panel uses the first and 99th percentiles of its own points. Color saturation preserves spatial detail. Use the table for magnitudes and the CSV for full extrema. White gaps indicate unsampled space.

| Field | Near mean | Near RMS | Far mean | Far RMS | Invalid values |
|---|---|---|---|---|---|
| u | 0.426141 | 0.488499 | 0.942346 | 0.975306 | 0 |
| v | 0.000641077 | 0.0136238 | 0.000644865 | 0.0275316 | 0 |
| p | -0.000856456 | 0.001141 | 0.00805823 | 0.0146001 | 0 |
| k | 1.4906e-08 | 1.67947e-08 | 1.15379e-07 | 3.01472e-07 | 0 |
| ep | 2.37141e-08 | 2.56144e-08 | 1.4242e-08 | 1.63861e-08 | 0 |

[Training log samples](loss.csv) · 356 entries across 1 log files. The highest recorded step is 35300 with loss 0.1052. Resets and duplicate log lines are retained. The loss scales depend on the objective.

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

Archive directory `giannakos/old/ver3/airfoil_ls_v2`. Selected near sample `network_checkpoint_ls_v2/constraints/interior_near_field.vtp`.

From this case’s `src/` directory, the historical entry point is `python airfoil_ke_wf.py`. Review the [runtime requirements](../../../docs/method.md) before launching. The saved results can be inspected without running the solver.

## Relevant literature

- [Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations](https://doi.org/10.1016/j.jcp.2018.10.045)
- [Pinned PhysicsNeMo Sym airfoil example, commit 0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c](https://github.com/NVIDIA/physicsnemo-sym/tree/0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c/examples/airfoil_pinn)
- [The numerical computation of turbulent flows](https://doi.org/10.1016/0045-7825(74)90029-2)
- [Physics-informed neural networks for solving Reynolds-averaged Navier–Stokes equations](https://doi.org/10.1063/5.0095270)
- [PhysicsNeMo Sym — Two Equation Turbulent Channel](https://docs.nvidia.com/physicsnemo/25.11/physicsnemo-sym/user_guide/intermediate/two_equation_turbulent_channel.html)
- [Aerodynamic characteristics of seven symmetrical airfoil sections through 180-degree angle of attack for use in aerodynamic analysis of vertical axis wind turbines](https://digital.library.unt.edu/ark:/67531/metadc1191254/)
