# M18 · Voronoi weighting on the enlarged domain

[Study index](../../../README.md) · [Methods and limitations](../../../docs/method.md) · [Field archive configurations](../../../results/matrix.csv)

**The near-field residuals decreased while the far-field viscosity ratio became extreme.** From step 50,000 to 100,000 the near-field continuity RMS fell from 0.002076 to 0.0004918. Over the same interval the largest sampled far-field νₜ/ν rose from 236.5 to 981,492.

## Why this case was run

Does weighting each interior point by its Voronoi cell area preserve turbulence through the transition from the far field to the airfoil? The diagnostic samples probe that transition independently of the training batches. The [annealing variant](../M19/README.md) tests a further change to the loss weights.

Comparison case · [M17](../M17/README.md)

## Implementation matrix

| Setting | M17 | M18 |
|---|---|---|
| Reynolds number / angle of attack | 6,000,000 / 0° | 6,000,000 / 0° |
| Closure and wall | High-Re k–ε, no-slip | High-Re k–ε, no-slip |
| Domain / geometry | 20c / TMR polygon | 20c / TMR polygon |
| Optimizer / initial rate | Adam / 1e-4 | Adam / 1e-4 |
| Near / far batch | 7,000 / 6,000 | 7,000 / 6,000 |
| Interior quadrature | Graded sampling cells | Voronoi |
| Adaptive loss weights | Off | Off |
| Evidence used | 100,000-step diagnostics | 100,000-step diagnostics |

At 100,000 steps, [M17](../M17/README.md#training-results-at-100000-steps) has a near-field continuity RMS of 0.000732 and an x-momentum RMS of 0.0002661. M18 lowers the former by 32.8% but increases the latter by 20.3%. The far-field maximum νₜ/ν rises from 823,780 to 981,492. The matched step removes the difference in training budget, although each configuration is represented by a single run.

## Flow fields at 200,000 steps

![M18 speed, pressure, turbulent kinetic energy and dissipation at step 200000](fields_200000.png)

**Failure analysis.** The median speed in the off-wall sample reached only 12.0% of the freestream speed. Surface pressure varied by just 3.00e-5 in model units. The extensive low-ε regions above and below the airfoil coincide with a broader failure to recover the outer flow.

The median uses 535 raw near-field points with 0.1 < x/c < 0.9 and 0.10 < |y/c| < 0.25. The maps linearly interpolate near, far and wall samples from the VTP export. Pressure uses a separate scale for each model. The turbulence panels show base-10 logarithms. Outer-edge shapes are sensitive to sparse sampling.

The optimizer step and the near, far and wall diagnostic extrema agree with this export. The 100,000-step comparison below uses the independent history records.

## What the archive shows

### Training history

| Step | Near continuity RMS | Near mean k | Far max νₜ/ν | Far ε equation RMS |
|---|---|---|---|---|
| 10000 | 0.0002791 | 1.5e-06 | 10.01 | 0.1555 |
| 25000 | 0.06489 | 6.268e-08 | 32.93 | 0.04692 |
| 50000 | 0.002076 | 5.96e-11 | 236.5 | 0.012 |
| 75000 | 0.001027 | 1.774e-12 | 5.548e+05 | 0.01017 |
| 90000 | 0.0005137 | 4.522e-12 | 8.685e+05 | 0.01268 |
| 100000 | 0.0004918 | 1.24e-12 | 9.815e+05 | 0.01081 |

The sharpest change in the displayed far-field peaks occurs between 50,000 and 75,000 steps, when the maximum grows by more than three orders of magnitude even as the ε equation RMS decreases.

### Equation diagnostics at 100,000 steps

The near and far samples each contain 2,048 fixed diagnostic points. Each other sample contains 512 points. Both runs record `graded-voronoi` at sampling epoch 100. RMS is the unweighted point statistic for the recorded residual. The gradient columns give the L2 norm of each equation's diagnostic loss gradient over network parameters.

| Equation | Near RMS | Far RMS | Near gradient L2 | Far gradient L2 |
| --- | --- | --- | --- | --- |
| Continuity | 0.0004918 | 0.00261 | 0.0001714 | 0.0001023 |
| x-momentum | 0.0003202 | 0.01057 | 0.0001356 | 0.0001629 |
| y-momentum | 6.512e-05 | 0.001452 | 1.263e-05 | 0.0002081 |
| k transport | 6.708e-06 | 0.008701 | 1.479e-06 | 0.009509 |
| ε transport | 1.637e-05 | 0.01081 | 1.203e-06 | 0.2978 |

### Near and far fields

Arithmetic means over sampled points can be sensitive to extreme values. The last column reports the largest sampled viscosity ratio.

| Sample | Mean k | Mean ε | Mean νₜ/ν | Max νₜ/ν |
| --- | --- | --- | --- | --- |
| inlet | 1.5e-06 | 1.216e-07 | 9.995 | 10.04 |
| upstream | 6.383e-07 | 4.568e-08 | 5.012 | 10.21 |
| near | 1.24e-12 | 1.016e-12 | 1.965e-06 | 0.002379 |
| far | 3.358e-07 | 1.649e-08 | 7562 | 9.815e+05 |
| outlet | 7.531e-07 | 7.752e-09 | 9.263e+04 | 9.171e+05 |
| top_bot | 1.5e-06 | 1.215e-07 | 9.999 | 10.03 |

### Boundary residuals

RMS values use the recorded boundary targets. The inlet and outer-edge turbulence errors are relative to the prescribed freestream values.

| Sample | u | v | Relative k | Relative ε |
| --- | --- | --- | --- | --- |
| inlet | 1.236e-05 | 1.575e-05 | 0.000128 | 0.0006766 |
| top_bot | 1.221e-05 | 2.893e-05 | 0.0001139 | 0.0003921 |

At the airfoil, the RMS no-slip residuals are 0.000258 for u and 9.213e-05 for v. The outlet pressure RMS is 1.878e-06.

### Interpretation

The inlet and outer edges reproduce a mean νₜ/ν close to 10. Near the airfoil, mean k and ε both approach the 1e-12 floor. Even the largest sampled near-field νₜ/ν stays below 0.0024. The small transport residuals are compatible with a nearly inactive turbulence closure there.

In the far field the ε loss gradient norm is about 31 times that of k and over 1,400 times the largest momentum gradient norm. The far-field viscosity peak was already 868,545 at step 90,000. The large value at 100,000 is therefore part of a pattern spanning at least two observations. These measurements alone cannot isolate the effect of Voronoi weighting.

## Surface and force comparisons

The wall residuals measure the no-slip condition. Computing pressure and friction coefficients, integrated lift and drag, or net mass flux requires spatial data at the same step. The supplied archive has no field export tied to step 100,000. Later or unversioned fields are excluded from this comparison.

## Source and reproducibility

[Solver](https://github.com/georgios-giannakos/PINNs-for-turbulent-aerodynamics/blob/8ee1975107ca2a16e92cff26d2012f31a8b9e6cf/ke_20c_v3_vw/airfoil_ke_corrected.py) · [Base configuration](https://github.com/georgios-giannakos/PINNs-for-turbulent-aerodynamics/blob/8ee1975107ca2a16e92cff26d2012f31a8b9e6cf/ke_20c_v3_vw/conf/config.yaml) · [Run instructions and methodology](https://github.com/georgios-giannakos/PINNs-for-turbulent-aerodynamics/blob/8ee1975107ca2a16e92cff26d2012f31a8b9e6cf/ke_20c_v3_vw/README.md)

The table of training history uses the indicated steps. All other diagnostic tables use the 100,000-step record.

In `network_checkpoint_ke_20c_v3_vw.zip`, select exactly `step == 100000` from `diagnostics_history.jsonl`, `gradient_history.jsonl` and `sampling_history.jsonl`. The diagnostic history extends to 200,000. Read `groups.*.residuals.*.rms`, `groups.*.fields.*.{mean,max}` and `regions.*.equations.*.l2`. Values are rounded after calculation.

## Relevant literature

- [Voronoi weights as approximate quadrature](https://arxiv.org/abs/1903.10206)
- [Understanding and Mitigating Gradient Flow Pathologies in Physics-Informed Neural Networks](https://doi.org/10.1137/20M1318043)
- [The numerical computation of turbulent flows](https://doi.org/10.1016/0045-7825(74)90029-2)
