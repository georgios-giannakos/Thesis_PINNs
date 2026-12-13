# M06c · 22C · unequal component penalties

[Study index](../../../README.md) · [Methods and limitations](../../../docs/method.md) · [All configurations](../../../results/matrix.csv)

## Why this case was run

Increase inlet and outer velocity penalties and rescale near-field momentum and continuity. This tests velocity enforcement at the cost of changing the relative importance of turbulence transport.

Comparison case · [M06b — Explicit wall-distance node](../../../models/Wall/M06b/README.md)

## Implementation matrix

| Setting | M06b | M06c |
|---|---|---|
| Re (source setting) | 1,000,000 | 1,000,000 |
| Equations | Steady RANS, k–ε | Steady RANS, k–ε |
| Wall treatment | Wall law with prescribed distance | Wall law with prescribed distance |
| Geometry | Legacy NACA implementation | Legacy NACA implementation |
| Architecture in source | 3 × fourier, 1 × fully_connected | 3 × fourier, 1 × fully_connected |
| Optimizer | adam | adam |
| Initial learning rate | 1e-4 | 1e-4 |
| Scheduler | tf_exponential_lr | tf_exponential_lr |
| Loss | custom-aggregator | custom-aggregator |
| Training limit in base YAML | 400000 | 400000 |
| Near / far batch | 7000 / 7000 | 7000 / 7000 |
| Field evidence | Unversioned inference | Unversioned inference |
| arch.fourier.frequencies | — | ["axis", [0, 1, 2, 3, 4]] |
| arch.fourier.frequencies_params | — | ["axis", [0, 1, 2, 3, 4]] |
| arch.fourier.layer_size | — | 512 |
| arch.fourier.nr_layers | — | 6 |
| arch.fully_connected.layer_size | — | 512 |
| arch.fully_connected.nr_layers | — | 6 |
| defaults | ["physicsnemo_default", {"arch": ["fourier", "fully_connected"]}, {"optimizer": "adam"}, {"scheduler": "tf_exponential_lr"}, {"loss": "custom-aggregator"}, "_self_"] | ["physicsnemo_default", {"arch": ["fully_connected", "fourier"]}, {"optimizer": "adam"}, {"scheduler": "tf_exponential_lr"}, {"loss": "custom-aggregator"}, "_self_"] |
| initialization_network_dir | "../u_tau_lookup/network_checkpoint/" | — |

<details>
<summary>File-by-file differences</summary>

| Path relative to src | Change |
|---|---|
| airfoil_ke_wf.py | modified |
| conf/config.yaml | modified |
| conf/loss/custom-aggregator.yaml | identical |
| custom_aggregator.py | identical |
| custom_airfoil_geometry.py | identical |
| custom_k_ep_ls.py | identical |

</details>

[Line-by-line changes to common files](changes.diff)

The comparison follows a research question. The source and base YAML describe the available implementation. Hydra overrides, restarts and the exact code used to write an unversioned field can differ.

## What the archive shows

The first boundary export gives **CD,p = 0.0228859** and **CL,p = 0.00513403** from pressure alone. Boundary speed RMS is 0.451227 U∞. At a wall-law sample, finite tangential speed is expected. Its physical interpretation depends on the offset.

The separate historical force record at step **59000** reports CD = 0.0229396, CL = -0.00485703, CD,p = 0.0228673 and CD,v = 7.22515e-05. The viscous share is 0.314964%. The archive associates these results by run name. The individual inference export may come from a different save.

Relative to the historical comparison value 0.0065 (Sandia Table 2, Eppler), the signed drag difference is +252.92%. Transition state, numerical method and field provenance limit the interpretation of that difference.

The mean streamwise component changes from 0.999696 U∞ in the far sample to 0.996482 U∞ in the near sample. Near-field transverse RMS is 0.0516077 U∞. The near-sample mean k is 0.0025553 and mean ε is 0.000590369 in chord-based units. These are point statistics. A different sampling density changes their interpretation.

### Interpretation

Historical pressure drag alone exceeds the entire reference drag by more than a factor of three. Adding the wall-law contribution raises total drag further to 0.02628. Adjusting the friction estimator alone cannot resolve the discrepancy.

### Near and far fields

![M06c velocity, pressure and available turbulence variables](fields.png)

Each panel uses the first and 99th percentiles of its own points. Color saturation preserves spatial detail. Use the table for magnitudes and the CSV for full extrema. White gaps indicate unsampled space.

| Field | Near mean | Near RMS | Far mean | Far RMS | Invalid values |
|---|---|---|---|---|---|
| u | 0.996482 | 1.00563 | 0.999696 | 1.00155 | 0 |
| v | -0.000713515 | 0.0516077 | -9.44204e-05 | 0.0118833 | 0 |
| p | -0.0227339 | 0.052772 | -0.00100542 | 0.0136648 | 0 |
| k | 0.0025553 | 0.00312309 | 0.000374488 | 0.000767723 | 0 |
| ep | 0.000590369 | 0.00466214 | 0.000132274 | 0.000450325 | 0 |

[Training log samples](loss.csv) · 593 entries across 1 log files. The highest recorded step is 59200 with loss 0.2785. Resets and duplicate log lines are retained. The loss scales depend on the objective.

## Surface and force comparisons

![Surface diagnostic for M06c](surface.png)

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

Archive directory `giannakos/old/0012_0deg/ke_wf/ree6_22C`. Selected near sample `outputs/airfoil_ke_wf/network_checkpoint/inferencers/near_field_1.vtp`.

From this case’s `src/` directory, the historical entry point is `python airfoil_ke_wf.py`. Review the [runtime requirements](../../../docs/method.md) before launching. The saved results can be inspected without running the solver.

Check the initialization directory in the archived YAML. M06a also depends on the frozen friction-velocity lookup weights. These weights are external to the code archive.

## Relevant literature

- [Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations](https://doi.org/10.1016/j.jcp.2018.10.045)
- [Pinned PhysicsNeMo Sym airfoil example, commit 0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c](https://github.com/NVIDIA/physicsnemo-sym/tree/0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c/examples/airfoil_pinn)
- [The numerical computation of turbulent flows](https://doi.org/10.1016/0045-7825(74)90029-2)
- [Physics-informed neural networks for solving Reynolds-averaged Navier–Stokes equations](https://doi.org/10.1063/5.0095270)
- [PhysicsNeMo Sym — Two Equation Turbulent Channel](https://docs.nvidia.com/physicsnemo/25.11/physicsnemo-sym/user_guide/intermediate/two_equation_turbulent_channel.html)
- [Aerodynamic characteristics of seven symmetrical airfoil sections through 180-degree angle of attack for use in aerodynamic analysis of vertical axis wind turbines](https://digital.library.unt.edu/ark:/67531/metadc1191254/)
