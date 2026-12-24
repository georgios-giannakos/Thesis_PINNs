# M17 · Large domain · regional mean loss

[Study index](../../../README.md) · [Methods and limitations](../../../docs/method.md) · [All configurations](../../../results/matrix.csv)

## Why this case was run

Normalize residual contributions across regions and track gradients. The [100,000-step diagnostics](#training-results-at-100000-steps) extend the comparison to M18 and M19. At the common 50,000-step comparison, the mean diagnostic near-field speed component falls to 0.14030 and flux imbalance rises to 3.9544%. Small lift coexists with negative drag. Local residual reduction alone misses this failure.

Comparison case · [M16 — Large domain · scaled turbulence](../../../models/TMR/M16/README.md)

## Implementation matrix

| Setting | M16 | M17 |
|---|---|---|
| Re (source setting) | 6,000,000 | 6,000,000 |
| Equations | Steady RANS, k–ε | Steady RANS, k–ε |
| Wall treatment | High-Re k–ε, physical no-slip | High-Re k–ε, physical no-slip |
| Geometry | TMR polygon | TMR polygon |
| Architecture in source | 4 × fully_connected | 4 × fully_connected |
| Optimizer | adam | adam |
| Initial learning rate | 1e-4 | 1e-4 |
| Scheduler | tf_exponential_lr | tf_exponential_lr |
| Loss | custom-aggregator | custom-aggregator |
| Training limit in base YAML | 1000000 | 1000000 |
| Near / far batch | 7000 / 6000 | 7000 / 6000 |
| Field evidence | Step 50000 | Step 50000 |
| custom.gradient_batch_size | — | 128 |
| custom.gradient_diagnostics_enabled | — | true |
| custom.gradient_diagnostics_interval | — | 1000 |
| custom.normalize_interior_by_area | — | true |
| custom.pde_ep_ref_factor | — | 1.0 |
| custom.pde_k_ref_factor | — | 1.0 |
| custom.pde_reference_mode | — | "freestream" |
| network_dir | "network_checkpoint_ke_20c_v2_graded" | "network_checkpoint_ke_20c_v3_graded" |

<details>
<summary>File-by-file differences</summary>

| Path relative to src | Change |
|---|---|
| adaptive_sampling.py | identical |
| airfoil_ke_corrected.py | modified |
| cloud_io.py | identical |
| conf/config.yaml | modified |
| conf/loss/custom-aggregator.yaml | identical |
| custom_aggregator.py | identical |
| custom_airfoil_geometry.py | identical |
| custom_k_ep_corrected.py | identical |
| diagnostics.py | identical |
| dynamic_sampling.py | identical |
| export_results.py | identical |
| graded_sampling.py | identical |
| gradient_diagnostics.py | added |
| normalization.py | added |
| preflight_geometry.py | identical |
| preview_sampling.py | modified |
| region_loss.py | added |
| sampling_solver.py | modified |
| test_adaptive_sampling.py | identical |
| test_graded_sampling.py | identical |
| test_v2.py | identical |
| test_v3.py | added |
| turbulence_scaling.py | identical |

</details>

[Line-by-line changes to common files](changes.diff)

The comparison follows a research question. The source and base YAML describe the available implementation. Hydra overrides, restarts and the exact code used to write an unversioned field can differ.

## Flow fields at 142,000 steps

![M17 speed, pressure, turbulent kinetic energy and dissipation at step 142000](fields_142000.png)

**Failure analysis.** The low-speed band extends upstream of the leading edge and well beyond the wall. The median speed in the off-wall sample was only 6.55% of the freestream speed. Surface pressure varied by just 1.08e-4 in model units, leaving little evidence of a leading-edge pressure rise.

The median uses 535 raw near-field points with 0.1 < x/c < 0.9 and 0.10 < |y/c| < 0.25. The maps linearly interpolate near, far and wall samples from the VTP export. Pressure uses a separate scale for each model. The turbulence panels show base-10 logarithms. Outer-edge shapes are sensitive to sparse sampling.

The optimizer step and the near, far and wall diagnostic extrema agree with this export. The 100,000-step comparison below uses the independent history records.

## Training results at 100,000 steps

**The near-field continuity error decreased, but turbulent transport remained weak near the airfoil.** At 100,000 steps the mean near-field k was 6.459e-12, about 4.3 millionths of its inlet mean. The largest sampled near-field νₜ/ν was only 0.003082. In the far field the same ratio reached 823,780.

### Training history

| Step | Near continuity RMS | Near mean k | Far max νₜ/ν | Far ε equation RMS |
|---|---|---|---|---|
| 10,000 | 0.0004056 | 1.5e-06 | 10.01 | 0.1556 |
| 25,000 | 0.07813 | 6.398e-08 | 48.64 | 0.07394 |
| 50,000 (first) | 0.002129 | 7.392e-11 | 6.347e+05 | 0.0122 |
| 50,000 (second) | 0.002182 | 7.396e-11 | 6.655e+05 | 0.01149 |
| 75,000 | 0.001064 | 5.138e-12 | 7.444e+05 | 0.009443 |
| 90,000 | 0.0009661 | 4.669e-12 | 7.265e+05 | 0.008395 |
| 100,000 | 0.000732 | 6.459e-12 | 8.238e+05 | 0.01145 |

Both records at 50,000 are shown in file order. Relative to either record, near-field continuity RMS fell by about two thirds by 100,000. Far-field ε transport RMS increased between 90,000 and 100,000, so the two regions did not improve together.

### Equation diagnostics at 100,000 steps

The near and far samples each contain 2,048 fixed diagnostic points. Each other sample contains 512 points. RMS is the unweighted point statistic. Gradient L2 is the norm of the corresponding diagnostic loss gradient over network parameters.

| Equation | Near RMS | Far RMS | Near gradient L2 | Far gradient L2 |
| --- | --- | --- | --- | --- |
| Continuity | 0.000732 | 0.002475 | 0.0001433 | 0.0001026 |
| x-momentum | 0.0002661 | 0.00994 | 0.0001471 | 0.0002993 |
| y-momentum | 6.702e-05 | 0.00138 | 8.537e-06 | 0.0001793 |
| k transport | 1.748e-05 | 0.007782 | 5.84e-06 | 0.01208 |
| ε transport | 3.783e-05 | 0.01145 | 5.29e-05 | 0.233 |

### Near and far fields

Arithmetic means over sampled points can be sensitive to extreme values. The last column reports the largest sampled viscosity ratio.

| Sample | Mean k | Mean ε | Mean νₜ/ν | Max νₜ/ν |
| --- | --- | --- | --- | --- |
| inlet | 1.5e-06 | 1.216e-07 | 9.988 | 10.08 |
| upstream | 5.929e-07 | 4.452e-08 | 4.428 | 10.08 |
| near | 6.459e-12 | 4.068e-12 | 6.717e-06 | 0.003082 |
| far | 3.348e-07 | 1.655e-08 | 2660 | 8.238e+05 |
| outlet | 6.405e-07 | 8.654e-09 | 3483 | 4.325e+04 |
| top_bot | 1.5e-06 | 1.215e-07 | 10 | 10.06 |

### Boundary residuals

RMS values use the recorded boundary targets. The inlet and outer-edge turbulence errors are relative to the prescribed freestream values.

| Sample | u | v | Relative k | Relative ε |
| --- | --- | --- | --- | --- |
| inlet | 2.04e-05 | 2.202e-05 | 0.0002349 | 0.001171 |
| top_bot | 1.712e-05 | 3.291e-05 | 0.0002207 | 0.0006913 |

At the airfoil, the RMS no-slip residuals are 0.0001918 for u and 0.000118 for v. The outlet pressure RMS is 1.517e-06.

### Interpretation

The inlet and top/bottom mean viscosity ratios are close to 10. Downstream, the outlet mean is 3,483 and the far-field mean is 2,660. The far-field ε gradient norm is about 19 times the k gradient norm and about 780 times the largest momentum gradient norm in that region. The gradients show a pronounced imbalance at this step. They do not establish its cause.

### Matched comparison at 100,000 steps

| Diagnostic | M17 · graded | M18 · Voronoi | M19 · Voronoi + annealing |
|---|---|---|---|
| Near continuity RMS | 0.000732 | 0.0004918 | 0.0001113 |
| Near x-momentum RMS | 0.0002661 | 0.0003202 | 0.0001545 |
| Near mean k | 6.459e-12 | 1.240e-12 | 1.198e-12 |
| Far max νₜ/ν | 823,780 | 981,492 | 18.30 |
| Wall u RMS | 0.0001918 | 0.0002580 | 0.002225 |

[M18](../M18/README.md) reduces near-field continuity RMS by 32.8% relative to M17, while x-momentum RMS rises by 20.3%. [M19](../M19/README.md) has the smallest near-field continuity residual and far-field viscosity peak, but its streamwise wall error is about 11.6 times that of M17. All three have near-field mean k below 1e-11.

### Evidence and limits

In `network_checkpoint_ke_20c_v3_graded.zip`, each of `diagnostics_history.jsonl`, `gradient_history.jsonl` and `sampling_history.jsonl` has exactly one record with `step == 100000`. The sampler reports epoch 100 and mode `graded`. The tables use the recorded residual RMS, field means and maxima, and per-equation gradient L2 norms.

The optimizer checkpoint records step 142,000. The k, ε and νₜ/ν maxima in the near, far and wall VTP files match the 142,000-step diagnostics and differ from those at 100,000. There is no separate spatial export for step 100,000 in this archive. Pressure, skin friction, lift, drag and net mass flux cannot be inferred from these summary statistics.

## Archived flow field at 50,000 steps

| Step | CD,p | CD,v | CD | CL | Cp RMSE | Cf RMSE | Median Cf ratio |
|---|---|---|---|---|---|---|---|
| 50000 | -4.03392e-05 | 6.37752e-08 | -4.02754e-05 | 2.85747e-05 | 0.201991 | 0.00361501 | 9.06793e-06 |

Using the native quadrature on this export gives CD = -7.3564e-06. Taking every second and every fourth surface point in the closed polygon gives -4.0274e-05 and -4.02689e-05. This spread measures extraction sensitivity at fixed network weights.

The mean streamwise component changes from 0.546143 U∞ in the far sample to 0.00506646 U∞ in the near sample. Near-field transverse RMS is 0.00129581 U∞. The near-sample mean k is 7.22274e-11 and mean ε is 1.89268e-11 in chord-based units. These are point statistics. A different sampling density changes their interpretation.

### Interpretation

Relative to M16, pressure RMSE improves from 0.21655 to 0.20199 while mass imbalance increases more than thirtyfold. The small negative pressure drag overwhelms the even smaller viscous term. Small lift in this state is consistent with a weak near-field flow.

### Near and far fields

![M17 velocity, pressure and available turbulence variables](fields.png)

Each panel uses the first and 99th percentiles of its own points. Color saturation preserves spatial detail. Use the table for magnitudes and the CSV for full extrema. White gaps indicate unsampled space.

| Field | Near mean | Near RMS | Far mean | Far RMS | Invalid values |
|---|---|---|---|---|---|
| u | 0.00506646 | 0.0272497 | 0.546143 | 0.66087 | 0 |
| v | -1.99103e-05 | 0.00129581 | -0.000880274 | 0.0205854 | 0 |
| p | -0.033319 | 0.0333192 | -0.00566251 | 0.0174076 | 0 |
| k | 7.22274e-11 | 7.00839e-10 | 3.0382e-07 | 4.84373e-07 | 0 |
| ep | 1.89268e-11 | 1.99706e-10 | 1.75976e-08 | 2.90178e-08 | 0 |

[Training log samples](loss.csv) · 491 entries across 1 log files. The highest step in this original loss CSV is 50000 with loss 0.001894. Resets and duplicate log lines are retained. The loss scales depend on the objective.

## Surface and force comparisons at 50,000 steps

![Surface diagnostic for M17](surface.png)

[Surface samples](surface.csv) · Cp uses the archived upstream pressure datum. Cf uses the tangential projection of the molecular stress from automatic derivatives.

![Total drag and lift for the TMR cases](../../../figures/tmr.png)

![Pressure and skin friction against CFL3D–SA](../../../figures/tmr_profiles.png)

The dashed drag reference is 0.00819. CFL3D–SA is a low-Mach numerical comparator at Re = 6 million. M12 uses 500,000 steps, M16 and M17 use 50,000, and M15 is shown at initialization. Only M16 and M17 share the displayed nonzero budget.

## Source and reproducibility

[Solver](src/airfoil_ke_corrected.py) · [Base configuration](src/conf/config.yaml) · [Field statistics](field_statistics.csv) · [Evidence and SHA-256](evidence.csv) · [Result record](result.json)

Archive directory `giannakos/PINNs-for-turbulent-aerodynamics/k_e_noslip_20c_v3`. Selected near sample `outputs/ke_20c_v3_control/network_checkpoint_ke_20c_v3_graded/training_history/step_0050000/inferencers/near_field_1.vtp`.

From this case’s `src/` directory, the historical entry point is `python airfoil_ke_corrected.py`. Review the [runtime requirements](../../../docs/method.md) before launching. The saved results can be inspected without running the solver.

## Relevant literature

- [Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations](https://doi.org/10.1016/j.jcp.2018.10.045)
- [Pinned PhysicsNeMo Sym airfoil example, commit 0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c](https://github.com/NVIDIA/physicsnemo-sym/tree/0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c/examples/airfoil_pinn)
- [The numerical computation of turbulent flows](https://doi.org/10.1016/0045-7825(74)90029-2)
- [Physics-informed neural networks for solving Reynolds-averaged Navier–Stokes equations](https://doi.org/10.1063/5.0095270)
- [Understanding and Mitigating Gradient Flow Pathologies in Physics-Informed Neural Networks](https://doi.org/10.1137/20M1318043)
- [2D NACA 0012 Airfoil Validation Case](https://tmbwg.github.io/turbmodels/naca0012_val.html)
- [2D NACA 0012 Airfoil Validation — SA Model Results](https://tmbwg.github.io/turbmodels/naca0012_val_sa.html)
