# M03 · Standard k–ε at one million

[Study index](../../../README.md) · [Methods and limitations](../../../docs/method.md) · [All configurations](../../../results/matrix.csv)

## Why this case was run

Introduce transport of turbulent kinetic energy and dissipation to model momentum transfer missing from the molecular branch. The legacy 10⁻⁴ output floor exceeds the inlet targets for both variables. At the selected historical step friction supplies only 2.17% of drag, despite apparent agreement in the total.

Comparison case · [M02e — Reynolds sweep · one million](../../../models/NS/M02e/README.md)

## Implementation matrix

| Setting | M02e | M03 |
|---|---|---|
| Re (source setting) | 1,000,000 | 1,000,000 |
| Equations | Steady NS | Steady RANS, k–ε |
| Wall treatment | No-slip, molecular viscosity | k–ε with physical wall constraints |
| Geometry | Legacy NACA implementation | Legacy NACA implementation |
| Architecture in source | 1 × fully_connected | 4 × fully_connected |
| Optimizer | adam | adam |
| Initial learning rate | inherited | 1e-4 |
| Scheduler | tf_exponential_lr | tf_exponential_lr |
| Loss | sum | custom-aggregator |
| Training limit in base YAML | 200000 | 400000 |
| Near / far batch | 7000 / 7000 | 7000 / 6000 |
| Field evidence | Unversioned inference | Unversioned inference |
| arch.fully_connected.activation_fn | — | "silu" |
| arch.fully_connected.adaptive_activations | — | false |
| arch.fully_connected.arch_type | — | "fully_connected" |
| arch.fully_connected.layer_size | — | 512 |
| arch.fully_connected.nr_layers | — | 6 |
| arch.fully_connected.skip_connections | — | false |
| arch.fully_connected.weight_norm | — | true |
| batch_size.airfoil | 640 | 512 |
| batch_size.inlet | 512 | 640 |
| batch_size.interior_far_field | 7000 | 6000 |
| batch_size.outlet | 512 | 640 |
| batch_size.top_bot | 512 | 640 |
| defaults | ["physicsnemo_default", {"arch": ["fully_connected"]}, {"scheduler": "tf_exponential_lr"}, {"optimizer": "adam"}, {"loss": "sum"}, "_self_"] | ["physicsnemo_default", {"optimizer": "adam"}, {"scheduler": "tf_exponential_lr"}, {"loss": "custom-aggregator"}, "_self_"] |
| jit | false | — |
| optimizer.lr | — | "1e-4" |
| scheduler.decay_steps | 2000 | 8000 |
| training.max_steps | 200000 | 400000 |

<details>
<summary>File-by-file differences</summary>

| Path relative to src | Change |
|---|---|
| airfoil.py | absent |
| airfoil_ke.py | added |
| conf/config.yaml | modified |
| conf/loss/custom-aggregator.yaml | added |
| custom_aggregator.py | added |
| custom_airfoil_geometry.py | modified |
| custom_k_ep_ls.py | added |

</details>

[Line-by-line changes to common files](changes.diff)

The comparison follows a research question. The source and base YAML describe the available implementation. Hydra overrides, restarts and the exact code used to write an unversioned field can differ.

## What the archive shows

The first boundary export gives **CD,p = 0.00630388** and **CL,p = 0.000304998** from pressure alone. Boundary speed RMS is 0.00122761 U∞. The no-slip target is zero. This measures velocity enforcement independently of the pressure integral.

The separate historical force record at step **200000** reports CD = 0.00620955, CL = -0.000226767, CD,p = 0.0060747 and CD,v = 0.000134851. The viscous share is 2.17167%. The archive associates these results by run name. The individual inference export may come from a different save.

Relative to the historical comparison value 0.0065 (Sandia Table 2, Eppler), the signed drag difference is -4.47%. Transition state, numerical method and field provenance limit the interpretation of that difference.

The mean streamwise component changes from 1.00009 U∞ in the far sample to 1.00765 U∞ in the near sample. Near-field transverse RMS is 0.0560793 U∞. The near-sample mean k is 0.000533955 and mean ε is 0.000102637 in chord-based units. These are point statistics. A different sampling density changes their interpretation.

### Interpretation

At 200,000 steps the historical drag rises from 0.001734 in M02e to 0.006210. Pressure accounts for the increase. The viscous term actually falls from 0.000334 to 0.000135. Agreement of total drag with the comparison value therefore gives little support for the predicted shear.

### Near and far fields

![M03 velocity, pressure and available turbulence variables](fields.png)

Each panel uses the first and 99th percentiles of its own points. Color saturation preserves spatial detail. Use the table for magnitudes and the CSV for full extrema. White gaps indicate unsampled space.

| Field | Near mean | Near RMS | Far mean | Far RMS | Invalid values |
|---|---|---|---|---|---|
| u | 1.00765 | 1.01482 | 1.00009 | 1.00167 | 0 |
| v | -0.000443839 | 0.0560793 | -8.67573e-06 | 0.0124138 | 0 |
| p | -0.024033 | 0.0583173 | -0.000628949 | 0.0631781 | 0 |
| k | 0.000533955 | 0.000782248 | 0.000144368 | 0.000229177 | 0 |
| ep | 0.000102637 | 0.000110021 | 0.000100644 | 0.00010181 | 0 |

[Training log samples](loss.csv) · 2,003 entries across 1 log files. The highest recorded step is 200100 with loss 4.936e-05. Resets and duplicate log lines are retained. The loss scales depend on the objective.

## Surface and force comparisons

![Surface diagnostic for M03](surface.png)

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

Archive directory `giannakos/old/0012_0deg/ke/k_e_ree6`. Selected near sample `outputs/airfoil_ke/inferencers/near_field_1.vtp`.

From this case’s `src/` directory, the historical entry point is `python airfoil_ke.py`. Review the [runtime requirements](../../../docs/method.md) before launching. The saved results can be inspected without running the solver.

## Relevant literature

- [Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations](https://doi.org/10.1016/j.jcp.2018.10.045)
- [Pinned PhysicsNeMo Sym airfoil example, commit 0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c](https://github.com/NVIDIA/physicsnemo-sym/tree/0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c/examples/airfoil_pinn)
- [The numerical computation of turbulent flows](https://doi.org/10.1016/0045-7825(74)90029-2)
- [Physics-informed neural networks for solving Reynolds-averaged Navier–Stokes equations](https://doi.org/10.1063/5.0095270)
- [Aerodynamic characteristics of seven symmetrical airfoil sections through 180-degree angle of attack for use in aerodynamic analysis of vertical axis wind turbines](https://digital.library.unt.edu/ark:/67531/metadc1191254/)
