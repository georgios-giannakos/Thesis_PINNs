# M13 · Offset wall function · compact domain

[Study index](../../../README.md) · [Methods and limitations](../../../docs/method.md) · [All configurations](../../../results/matrix.csv)

## Why this case was run

[M12](../M12/README.md) captured much of the pressure distribution but substantially underestimated skin friction. M13 tests whether a Launder–Spalding wall function at a finite distance into the fluid can sustain wall stress. At the reported 100,000 steps, **none of the 512 samples reached y⁺ = 30**. The inlet predictions for both turbulence variables had reached their numerical floor.

## Implementation matrix

| Setting | M12 | M13 |
|---|---|---|
| Geometry and operating point | TMR NACA 0012, Re = 6,000,000, α = 0° | Same |
| Equations | Steady RANS, high-Re k–ε | Same |
| Networks | Four fully connected networks, 6 × 512 SiLU | Same |
| Optimizer and decay | Adam, 10⁻⁴, factor 0.95 every 8,000 steps | Same |
| Near / far batch | 7,000 / 6,000 | 7,000 / 6,000 |
| Surface condition | u = v = k = 0 at W | Normal velocity, tangential law, shear and ε at P |
| Surface weights | Unit | 1 / 10 / 1 / 1 |
| Turbulence outputs | Inlet-scaled softplus | Shifted softplus, scales 10⁻³ and 10⁻² |
| Initialization near the wall | Free stream | Distance-dependent seed |
| Training limit in base YAML | 1,000,000 | 1,000,000 |
| Selected evidence | Step 500,000 | Eight constraint files, reported step 100,000 |

The geometric offset is d/c = 80 / (6 × 10⁶ × 0.04) = 0.00033333. The solver excludes the strip between the surface W and the offset point P. The model evaluates local y⁺ = uτ d / ν using uτ = Cμ¹⁄⁴ √k. The nominal value 80 sets the sampling distance. Local turbulence determines the achieved value.

[Configuration changes](changes.diff) · [Wall geometry](src/wall_geometry.py) · [Wall law and initialization](src/wall_model.py) · [Wall checks](src/preflight_wf.py)

## What the archive shows

| Diagnostic | Observed | Target or interpretation |
|---|---:|---|
| Inlet u RMS error | 3.38 × 10⁻⁴ | u = 1 |
| Inlet k, all 640 points | 10⁻¹² | 1.5 × 10⁻⁶ |
| Inlet ε, all 640 points | 10⁻¹² | 1.215 × 10⁻⁷ |
| Median / maximum y⁺ | 1.36 / 12.22 | Nominal 80 |
| Linear wall-law branch | 492 / 512 | y⁺ ≤ 11.2247 |
| Median signed Cf | 8.18 × 10⁻⁷ | Cf = 2 τmodel in solver units |

### Interpretation

The wall closure operates almost entirely on its linear branch. The median raw inlet outputs are −307.4 for k and −187.2 for ε. At those values softplus has negligible local sensitivity. This snapshot documents severe turbulence collapse. It cannot establish when it began or which training change caused it. Different initialization, output scaling and training durations also limit a direct comparison with M12.

### Near and far fields

![Velocity, pressure, k and ε at the M13 interior constraint points](fields.png)

| Field | Near mean | Near RMS | Far mean | Far RMS | Invalid values |
|---|---:|---:|---:|---:|---:|
| u | 0.971388 | 0.99474 | 1.00438 | 1.00755 | 0 |
| v | 0.000401296 | 0.0425317 | 1.2552e-05 | 0.0064887 | 0 |
| p | -0.0235277 | 0.0428372 | 0.00275374 | 0.00996914 | 0 |
| k | 3.76242e-07 | 2.18202e-06 | 1.46442e-09 | 7.34141e-08 | 0 |
| ε | 2.37157e-06 | 2.40076e-05 | 2.74174e-09 | 1.02681e-07 | 0 |

These are unweighted point statistics. At a threshold of 1.01 × 10⁻¹², the fractions at or near the floor are 72.73% (k) and 55.67% (ε) in the near batch and 99.30% and 98.07% in the far batch. Each panel uses a separate colour range.

## Surface diagnostics

![Local wall coordinate and signed skin friction on both sides](surface.png)

[Surface samples](surface.csv) pair physical wall coordinates with offset predictions. The boundary export lacks pressure. Total CD, CL and Cp remain unreported. The [surface postprocessor](src/surface_coefficients.py) requires a suitable inference export for integrated loads.

## Source and reproducibility

[Solver](src/airfoil_ke_wf.py) · [Base configuration](src/conf/config.yaml) · [Field statistics](field_statistics.csv) · [Evidence and SHA-256](evidence.csv) · [Result record](result.json)

The source snapshot comes from [k_e_wf at a3fca6e](https://github.com/georgios-giannakos/PINNs-for-turbulent-aerodynamics/tree/a3fca6eca1a3cc5a1e57b5c3ea257890d49842a9/k_e_wf). The supplied directory identifies a 200,000-step training limit. The reported step comes from the operator. The files carry neither a step identifier nor the exact runtime revision. Preserve a frozen copy of the eight files at the paths in the evidence table for archive verification. The live constraints directory can be overwritten during training.

From this case's `src/` directory in the [PhysicsNeMo Sym environment](../../../docs/method.md), use a fresh output directory for a new run.

~~~bash
python preflight_geometry.py --device cuda:0
python preflight_wf.py --device cuda:0
python airfoil_ke_wf.py training.max_steps=200000 network_dir=network_checkpoint_ke_wf_replay
~~~

## Relevant literature

- [Launder and Spalding, The numerical computation of turbulent flows](https://doi.org/10.1016/0045-7825(74)90029-2)
- [NASA TMR · NACA 0012 validation case](https://tmbwg.github.io/turbmodels/naca0012_val.html)
