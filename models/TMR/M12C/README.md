# M12C · Relative free-stream turbulence residuals

[Study index](../../../README.md) · [M12 baseline](../M12/README.md) · [Solver](src/airfoil_ke_corrected.py) · [Configuration](src/conf/config.yaml)

## Experiment

Train the M12 NACA 0012 case at zero incidence and Re = 6,000,000. At the inlet and the top and bottom boundaries, prescribe zero targets for `k_bc_rel = (k − k∞)/k∞` and `ep_bc_rel = (ε − ε∞)/ε∞`. The nodes operate on physical nondimensional turbulence outputs after the positive transform. The targets are k∞ = 1.5 × 10⁻⁶ and ε∞ = 1.215 × 10⁻⁷. The signed residual gives the fractional error at each point. Both have unit loss weights.

The original M12 near-field multiplier is 2 max(SDF, 0) for continuity, both momenta and both turbulence equations. The wall target is k = 0. M12C uses the baseline initialization, sampling and Adam schedule. Its dedicated checkpoint directory is `network_checkpoint_M12C`. Results are pending.

## Clone and run

In the server's M12 PhysicsNeMo Sym environment, run the following from the parent directory for a fresh checkout. The command selects 500,000 steps to match the M12 comparison. The base YAML retains the original training limit.

~~~bash
git clone --branch main --depth 1 --filter=blob:none --sparse \
  https://github.com/georgios-giannakos/Thesis_PINNs.git M12C_run &&
cd M12C_run &&
git sparse-checkout set models/TMR/M12C &&
cd models/TMR/M12C &&
bash train.sh training.max_steps=500000
~~~

The launcher records constraints and inferencers at step zero and every 10,000 steps under the active network directory's `training_history/`. PhysicsNeMo saves restart weights separately. From an existing M12C checkout, repeat the same training command to resume. Inspect `pred_k_bc_rel` and `pred_ep_bc_rel` in the archived inlet and top/bottom constraints. Compare their RMS values and the upper/lower field symmetry at the same steps as M12.
