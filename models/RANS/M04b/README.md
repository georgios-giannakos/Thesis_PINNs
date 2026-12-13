# M04b · BFGS and distance weighting

[Study index](../../../README.md) · [Methods and limitations](../../../docs/method.md) · [All configurations](../../../results/matrix.csv)

## Why this case was run

Test a different optimizer together with distance-dependent PDE penalties. Several terms change at once. The BFGS configuration alone cannot date the exported field.

Comparison case · [M04a — Boundary-weight trial](../../../models/RANS/M04a/README.md)

## Implementation matrix

| Setting | M04a | M04b |
|---|---|---|
| Re (source setting) | 1,000,000 | 1,000,000 |
| Equations | Steady RANS, k–ε | Steady RANS, k–ε |
| Wall treatment | k–ε with physical wall constraints | k–ε with physical wall constraints |
| Geometry | Legacy NACA implementation | Legacy NACA implementation |
| Architecture in source | 4 × fully_connected | 4 × fully_connected |
| Optimizer | adam | bfgs |
| Initial learning rate | 1e-4 | 1.0 |
| Scheduler | tf_exponential_lr | tf_exponential_lr |
| Loss | custom-aggregator | custom-aggregator |
| Training limit in base YAML | 400000 | 201000 |
| Near / far batch | 7000 / 6000 | 3500 / 3000 |
| Field evidence | Unversioned inference | Unversioned inference |
| batch_size.interior_far_field | 6000 | 3000 |
| batch_size.interior_near_field | 7000 | 3500 |
| defaults | ["physicsnemo_default", {"optimizer": "adam"}, {"scheduler": "tf_exponential_lr"}, {"loss": "custom-aggregator"}, "_self_"] | ["physicsnemo_default", {"optimizer": "bfgs"}, {"scheduler": "tf_exponential_lr"}, {"loss": "custom-aggregator"}, "_self_"] |
| optimizer.history_size | — | 20 |
| optimizer.lr | "1e-4" | 1.0 |
| optimizer.max_iter | — | 10000 |
| scheduler.decay_rate | 0.95 | 1.0 |
| scheduler.decay_steps | 8000 | 10000 |
| training.max_steps | 400000 | 201000 |

<details>
<summary>File-by-file differences</summary>

| Path relative to src | Change |
|---|---|
| airfoil_ke.py | modified |
| conf/config.yaml | modified |
| conf/loss/custom-aggregator.yaml | identical |
| custom_aggregator.py | identical |
| custom_airfoil_geometry.py | identical |
| custom_k_ep_ls.py | identical |

</details>

[Line-by-line changes to common files](changes.diff)

The comparison follows a research question. The source and base YAML describe the available implementation. Hydra overrides, restarts and the exact code used to write an unversioned field can differ.

## What the archive shows

All 200,000 exported scalar predictions in the two 20,000-point, five-variable fields are nonfinite. The boundary has 2,560 nonfinite entries. The gray points show sampling coordinates only. These files cannot support a pressure profile or a force integral. The optimizer configuration alone does not identify the numerical cause.

### Interpretation

M04a generated finite fields. Here the loss of finiteness affects both spatial regions and every output channel. That breadth rules out a plotting range error. Distinguishing an unstable update from a corrupted checkpoint would require a finite state bracketing the first failure.

### Near and far fields

![M04b velocity, pressure and available turbulence variables](fields.png)

Gray markers indicate the sampled positions. An invalid prediction has no color scale.

| Field | Near mean | Near RMS | Far mean | Far RMS | Invalid values |
|---|---|---|---|---|---|
| u | — | — | — | — | 40000 |
| v | — | — | — | — | 40000 |
| p | — | — | — | — | 40000 |
| k | — | — | — | — | 40000 |
| ep | — | — | — | — | 40000 |

[Training log samples](loss.csv) · 2,005 entries across 1 log files. The highest recorded step is 200100 with loss 4.936e-05. Resets and duplicate log lines are retained. The loss scales depend on the objective.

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

[Solver](src/airfoil_ke.py) · [Base configuration](src/conf/config.yaml) · [Field statistics](field_statistics.csv) · [Evidence and SHA-256](evidence.csv) · [Result record](result.json)

Archive directory `giannakos/old/0012_0deg/ke/bad/k_e_test_bfgs`. Selected near sample `outputs/airfoil_ke/inferencers/near_field_1.vtp`.

From this case’s `src/` directory, the historical entry point is `python airfoil_ke.py`. Review the [runtime requirements](../../../docs/method.md) before launching. The saved results can be inspected without running the solver.

## Relevant literature

- [Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations](https://doi.org/10.1016/j.jcp.2018.10.045)
- [Pinned PhysicsNeMo Sym airfoil example, commit 0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c](https://github.com/NVIDIA/physicsnemo-sym/tree/0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c/examples/airfoil_pinn)
- [The numerical computation of turbulent flows](https://doi.org/10.1016/0045-7825(74)90029-2)
- [Physics-informed neural networks for solving Reynolds-averaged Navier–Stokes equations](https://doi.org/10.1063/5.0095270)
- [Aerodynamic characteristics of seven symmetrical airfoil sections through 180-degree angle of attack for use in aerodynamic analysis of vertical axis wind turbines](https://digital.library.unt.edu/ark:/67531/metadc1191254/)
