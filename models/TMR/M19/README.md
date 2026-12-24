# M19 · Voronoi weighting with adaptive loss weights

[Study index](../../../README.md) · [Methods and limitations](../../../docs/method.md) · [Field archive configurations](../../../results/matrix.csv)

**Annealing reduced the extreme viscosity ratios seen in [VW](../M18/README.md), but near-field turbulence remained close to the numerical floor.** The maximum sampled νₜ/ν in the far field was 18.30, compared with 981,492 for VW. At the airfoil the streamwise no-slip error increased by a factor of 8.6.

## Why this case was run

Can adaptive loss weights improve the balance between the five PDEs and the boundary conditions when the spatial quadrature stays fixed? The comparison uses the same training step as VW, with annealing enabled and RAD disabled in the archived Hydra configuration.

Comparison case · [M18](../M18/README.md)

## Implementation matrix

| Setting | M18 | M19 |
|---|---|---|
| Reynolds number / angle of attack | 6,000,000 / 0° | 6,000,000 / 0° |
| Closure and wall | High-Re k–ε, no-slip | High-Re k–ε, no-slip |
| Domain / geometry | 20c / TMR polygon | 20c / TMR polygon |
| Optimizer / initial rate | Adam / 1e-4 | Adam / 1e-4 |
| Near / far batch | 7,000 / 6,000 | 7,000 / 6,000 |
| Interior quadrature | Voronoi | Voronoi |
| Adaptive loss weights | Off | On |
| Evidence used | 100,000-step diagnostics | 100,000-step diagnostics |

Both runs use the same solver entry point. M19 enables loss annealing in the aggregator with automatic reference selection.

## Flow fields at 128,000 steps

![M19 speed, pressure, turbulent kinetic energy and dissipation at step 128000](fields_128000.png)

**Failure analysis.** The median speed in the off-wall sample was only 0.419% of the freestream speed. Both k and ε approach their floor in a long downstream band. The more moderate viscosity ratios reported at 100,000 steps did not translate into a credible flow around the airfoil at this later export.

The median uses 535 raw near-field points with 0.1 < x/c < 0.9 and 0.10 < |y/c| < 0.25. The maps linearly interpolate near, far and wall samples from the VTP export. Pressure uses a separate scale for each model. The turbulence panels show base-10 logarithms. Outer-edge shapes are sensitive to sparse sampling.

The optimizer step and the near, far and wall diagnostic extrema agree with this export. The 100,000-step comparison below uses the independent history records.

## What the archive shows

### Training history

| Step | Near continuity RMS | Near mean k | Far max νₜ/ν | Far ε equation RMS |
|---|---|---|---|---|
| 10000 | 0.0002911 | 1.5e-06 | 10.04 | 0.1557 |
| 25000 | 0.0008061 | 4.507e-08 | 46.77 | 0.008378 |
| 50000 | 0.0002053 | 3.384e-11 | 17.37 | 0.004721 |
| 75000 | 0.002508 | 2.31e-12 | 18.92 | 0.005199 |
| 90000 | 0.00089 | 1.599e-12 | 16.34 | 0.004646 |
| 100000 | 0.0001113 | 1.198e-12 | 18.3 | 0.005382 |

The far-field peak remained below 20 at all four displayed observations from 50,000 onward. Over that interval near-field k continued to fall, and continuity RMS rose at 75,000 before recovering.

### Equation diagnostics at 100,000 steps

The near and far samples each contain 2,048 fixed diagnostic points. Each other sample contains 512 points. Both runs record `graded-voronoi` at sampling epoch 100. RMS is the unweighted point statistic for the recorded residual. The gradient columns give the L2 norm of each equation's diagnostic loss gradient over network parameters.

| Equation | Near RMS | Far RMS | Near gradient L2 | Far gradient L2 |
| --- | --- | --- | --- | --- |
| Continuity | 0.0001113 | 0.002629 | 0.0005662 | 0.00607 |
| x-momentum | 0.0001545 | 0.009326 | 7.872e-05 | 0.01153 |
| y-momentum | 5.14e-05 | 0.001297 | 8.948e-06 | 0.001812 |
| k transport | 1.581e-06 | 0.006099 | 1.252e-07 | 0.03133 |
| ε transport | 1.621e-05 | 0.005382 | 1.884e-06 | 0.07691 |

### Near and far fields

Arithmetic means over sampled points can be sensitive to extreme values. The last column reports the largest sampled viscosity ratio.

| Sample | Mean k | Mean ε | Mean νₜ/ν | Max νₜ/ν |
| --- | --- | --- | --- | --- |
| inlet | 1.498e-06 | 1.219e-07 | 9.93 | 10.01 |
| upstream | 5.591e-07 | 4.186e-08 | 4.119 | 9.92 |
| near | 1.198e-12 | 1.112e-12 | 7.318e-07 | 0.0002077 |
| far | 3.209e-07 | 1.669e-08 | 3.95 | 18.3 |
| outlet | 4.775e-07 | 1.612e-08 | 9.872 | 22.49 |
| top_bot | 1.5e-06 | 1.215e-07 | 10 | 10.04 |

### Boundary residuals

RMS values use the recorded boundary targets. The inlet and outer-edge turbulence errors are relative to the prescribed freestream values.

| Sample | u | v | Relative k | Relative ε |
| --- | --- | --- | --- | --- |
| inlet | 0.002244 | 2.493e-05 | 0.001712 | 0.003827 |
| top_bot | 0.005935 | 2.293e-05 | 0.0001743 | 0.0008503 |

At the airfoil, the RMS no-slip residuals are 0.002225 for u and 9.574e-05 for v. The outlet pressure RMS is 2.963e-05.

### Adaptive loss weights

The update at step 100,000 used u as its reference. These multipliers apply to the loss terms. The diagnostic gradient norms above come from a separate evaluation.

| Term | Multiplier |
| --- | --- |
| u | 1 |
| v | 664.8 |
| k_bc_rel | 124.8 |
| ep_bc_rel | 12.78 |
| p | 1000 |
| k_wall_scaled | 1000 |
| continuity | 859.9 |
| momentum_x | 1000 |
| momentum_y | 1000 |
| k_equation | 884.8 |
| ep_equation | 868.4 |

### Interpretation

Compared with VW, near-field continuity RMS fell by 77.4% and far-field ε transport RMS fell by 50.2%. Far-field continuity changed little (+0.75%). The streamwise velocity residual increased at the inlet, outer edges and airfoil. Several multipliers approached 1,000 while the reference u remained at 1. This is a trade-off between the measured errors, and a single pair of runs cannot establish its cause.

The near-field mean k was less than one millionth of the inlet mean. Even the largest sampled near-field νₜ/ν was only 0.000208. The more moderate outlet ratios therefore do not demonstrate recovery of turbulent transport near the airfoil.

## Surface and force comparisons

The wall residuals measure the no-slip condition. Computing pressure and friction coefficients, integrated lift and drag, or net mass flux requires spatial data at the same step. The supplied archive has no field export tied to step 100,000. Later or unversioned fields are excluded from this comparison.

## Source and reproducibility

[Solver](https://github.com/georgios-giannakos/PINNs-for-turbulent-aerodynamics/blob/8ee1975107ca2a16e92cff26d2012f31a8b9e6cf/ke_20c_v3_vw_la/airfoil_ke_corrected.py) · [Base configuration](https://github.com/georgios-giannakos/PINNs-for-turbulent-aerodynamics/blob/8ee1975107ca2a16e92cff26d2012f31a8b9e6cf/ke_20c_v3_vw_la/conf/config.yaml) · [Run instructions and methodology](https://github.com/georgios-giannakos/PINNs-for-turbulent-aerodynamics/blob/8ee1975107ca2a16e92cff26d2012f31a8b9e6cf/ke_20c_v3_vw_la/README.md)

The table of training history uses the indicated steps. All other diagnostic tables use the 100,000-step record.

In `ke_20c_v3_vw_la.zip`, select exactly `step == 100000` from `diagnostics_history.jsonl`, `gradient_history.jsonl`, `annealing_history.jsonl` and `sampling_history.jsonl`. The diagnostic history extends to 128,000. Read `groups.*.residuals.*.rms`, `groups.*.fields.*.{mean,max}` and `regions.*.equations.*.l2`. Values are rounded after calculation.

## Relevant literature

- [Voronoi weights as approximate quadrature](https://arxiv.org/abs/1903.10206)
- [Understanding and Mitigating Gradient Flow Pathologies in Physics-Informed Neural Networks](https://doi.org/10.1137/20M1318043)
- [The numerical computation of turbulent flows](https://doi.org/10.1016/0045-7825(74)90029-2)
