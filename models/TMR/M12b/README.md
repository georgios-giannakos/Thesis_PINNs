# M12b · Uniform near-field weights

[Study index](../../../README.md) · [Methods and limitations](../../../docs/method.md) · [M12 baseline](../M12/README.md)

## Research question

Does removing the distance multiplier from the five near-field PDE residuals improve skin friction while preserving pressure accuracy and mass balance? At step 500,000, [M12](../M12/README.md) had a median Cf/Cf,SA of 0.0134. M12b is ready for training. Its results are pending.

## Implementation matrix

| Setting | M12 | M12b |
|---|---|---|
| Near-field λ for continuity, both momenta, k and ε | 2 max(SDF, 0) | 1 |
| Geometry and operating point | TMR NACA 0012, Re = 6,000,000, α = 0° | Same |
| Turbulence and wall | High-Re k–ε, physical no-slip, k target 0 | Same |
| Output floor | 10⁻¹² | Same |
| Networks | Four 6 × 512 SiLU networks | Same |
| Training | Adam, 10⁻⁴, decay 0.95 every 8,000 steps | Same |
| Near / far batch | 7,000 / 6,000 | Same |
| Sampling seed / refresh | 1701 / 1,000 steps | Same |
| Training limit in base YAML | 1,000,000 | 500,000 for the matched comparison |
| Checkpoint directory | network_checkpoint_ke_noslip | network_checkpoint_ke_noslip_m12b |

[Solver](src/airfoil_ke_corrected.py) · [Configuration](src/conf/config.yaml) · [Exact changes to baseline files](changes.diff)

The signed distance still defines the geometry. Area weights still enter the loss. Setting λ to one changes both the spatial emphasis and the total size of the near-field loss relative to other constraints. The sampling seed controls point generation. Initial network weights can differ across runs.

## Run on the server

Use the single-GPU PhysicsNeMo Sym environment used for M12, including PyTorch and Warp. Run from the M12b directory. Start with a fresh output directory to avoid resuming an earlier run.

~~~bash
python src/preflight_geometry.py --device cuda:0
python src/archive_training.py --self-test
bash train.sh
~~~

For a short runtime check, run this separately before training.

~~~bash
bash train.sh training.max_steps=1100 network_dir=smoke_m12b
~~~

The launcher accepts Hydra overrides. For a 200,000-step budget use `bash train.sh training.max_steps=200000` in place of the default run. Repeat the same command with the same working directory to resume from an existing PhysicsNeMo checkpoint. Check the restored step in the log.

The [archive launcher](src/archive_training.py) comes from [the original training repository](https://github.com/georgios-giannakos/PINNs-for-turbulent-aerodynamics/blob/a3fca6eca1a3cc5a1e57b5c3ea257890d49842a9/tools/archive_training.py). It saves constraints, inferencers, configuration and a hash manifest under the active network directory in `training_history/step_XXXXXXX/` at step 0 and every 10,000 steps. PhysicsNeMo manages model and optimizer checkpoints separately. Keep the 1,000-step inference cadence aligned with resampling.

## Evaluation

At the first snapshot check that all five `lambda_*` arrays in `constraints/interior_near_field.vtp` equal one. Compare at common 50,000-step intervals through the selected limit. Use the same closed contour and the same 199 stations per side as [M12](../../../results/M12_profiles.csv). Record Cp and Cf RMSE, signed Cf, CD split by pressure and shear, CL, inlet turbulence errors, near-field νt/ν and the integrated continuity residual. Inspect the distribution of near-wall residuals before applying λ. Compare the full sequence to avoid selecting a step solely for its total drag.
