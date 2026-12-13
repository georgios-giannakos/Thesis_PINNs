# Methods, evidence and interpretation

[Study index](../README.md) · [All configurations](../results/matrix.csv) · [Condition-specific diagnostics](../results/forces.csv)

## Inclusion and provenance

Backups, exports and monitor histories are grouped by their local implementation. Standalone source folders, unexecuted alternatives, empty logs and copies without results are excluded. The first nominal NACA 0012 export at zero angle provides a consistent visual probe. For modern runs the selected export comes from a numbered training-history directory. An unversioned field cannot be assigned the last step of a neighboring log. M15 is an initialization field. M04b retains its failed export explicitly.

The rationale on each page reconstructs the numerical question posed by a change. A predecessor identifies the comparison used to interpret it. The matrix compares the archived entry point and base YAML. A file inventory and diffs show additions, removals and changed source lines. Identical source files can accompany different run states. Recorded budgets, initialization, batch sizes, training points and compute cost must all be considered before making causal claims.

## Units and integration

The chord c, freestream speed U∞ and density ρ set the scales. Coordinates are x/c and y/c. Velocity is divided by U∞, pressure by ρU∞², k by U∞² and ε by U∞³/c. The plotted means and RMS values count samples equally. The [weighted diagnostics](../results/weighted_diagnostics.csv) identify where integration weights are actually present.

For a counterclockwise contour, the outward normal from the solid multiplied by segment length is (dy, −dx). Pressure drag and lift at zero incidence follow from −2 Σ p̄* dy and 2 Σ p̄* dx with segment means and a closing segment. A constant pressure shift cancels. A closed integral can still use the wrong physical contour, as the [M03C spatial samples](../results/M03C.csv) show. The test uses the legacy geometry and a signed-distance tolerance of 10⁻⁵ chord. Its seven point sets are spatial samples of one condition.

Cp = 2(p* − p∞*). Historical 2p* profiles use the imposed outlet datum. Modern comparisons use the archived upstream pressure mean. Skin friction Cf = 2 t · τ n/(ρU∞²), with the local tangent directed toward increasing x/c on each side. The modern molecular stress uses ν(∇u + ∇uᵀ) and the stored automatic derivatives. A wall-law magnitude 2(uτ/U∞)² loses direction. Legacy surface pressure and velocity alone cannot determine signed wall shear. Blank coefficient cells indicate missing or ineligible measurements.

## Comparing the evidence

- The [historical record](../results/historical.csv) preserves step-specific values from thesis tables. Matching by run name does not bind a particular unversioned VTP to those totals. Lift conventions differ, so historical plots display |CL|. A uniform or suppressed flow can also pass a zero-lift symmetry check.
- The [Reynolds sweep](../figures/ns_sweep.png) uses historical numerical comparison values. The one-million and ten-million lines use the Sandia/Eppler values recorded in the study. The 50,000 value is a log-Re interpolation between 40,000 and 80,000. The 1,000 and 100,000 values are approximate comparisons attributed to Kurtulus and Yousefi et al. in the source register. Their exact settings have not been independently recovered. They are unsuitable for a definitive validation ranking. The Ver1 pressure and friction figures are original thesis plots from the revised 261026 analysis.
- The [NASA TMR case](https://tmbwg.github.io/turbmodels/naca0012_val.html) uses a modified sharp trailing edge. The [CFL3D–SA data](https://tmbwg.github.io/turbmodels/naca0012_val_sa.html) are representative CFD at Mach 0.15 on an 897 × 257 grid. The comparison uses Re = 6 × 10⁶, zero incidence, CD = 0.00819 and the supplied pressure and friction distributions. Compressibility, transition, outer-boundary placement and turbulence closure affect comparability. The reference curves cover 199 shared stations from x/c = 0.01 to 0.99 in the [M12](../results/M12_profiles.csv), [M16](../results/M16_profiles.csv) and [M17](../results/M17_profiles.csv) tables. RMSE pools both sides.
- At the same 50,000-step budget the [net flux](../results/mass_balance.csv) changes from −0.048288 in M16 to −1.581396 in M17. The magnitude relative to inlet flux changes from 0.1208% to 3.9544%. Surface derivatives, near-field velocity, pressure shape and integrated balance should be read together. See the [numbered snapshot series](../results/tmr_history.csv).
- A high-Re k–ε closure with physical no-slip still requires an appropriate near-wall formulation. The legacy output floor also makes certain inlet targets unreachable. Training longer alone cannot change either mathematical constraint. Short monitor histories establish behavior at the recorded steps. The reason a run stopped remains unknown without explicit termination evidence.

## Runtime and source lineage

The archived environment lists Python 3.11.15, NVIDIA PhysicsNeMo 2.0.0, PhysicsNeMo Sym 2.5.0a0, PyTorch 2.11.0, Warp 1.12.0 and Hydra 1.3.2. These are provenance details from the local environment file. Exact compatibility across all historical branches is unverified. Check the selected YAML and initialization directories before use. Stage-based configurations may start at initialization. A base training limit does not certify completion.

The Git checkout carries the archived solver and supporting local modules for each selected case. Changes are documented separately so the original solver text and its SHA-256 can be checked. The public verification tool uses the Python standard library. The optional gallery renderer needs NumPy, Matplotlib and Pillow plus the original VTP files. The archive was analyzed without launching new training.

## Bibliography and use

- **R1** · Raissi, M.; Perdikaris, P.; Karniadakis, G. E. (2019). [Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations](https://doi.org/10.1016/j.jcp.2018.10.045). PINN formulation.
- **R2** · Launder, B. E.; Spalding, D. B. (1974). [The numerical computation of turbulent flows](https://doi.org/10.1016/0045-7825(74)90029-2). Physical closure.
- **R3** · NASA / Turbulence Modeling Resource (2025). [2D NACA 0012 Airfoil Validation Case](https://tmbwg.github.io/turbmodels/naca0012_val.html). Benchmark definition.
- **R4** · NASA / Turbulence Modeling Resource (2025). [2D NACA 0012 Airfoil Validation — SA Model Results](https://tmbwg.github.io/turbmodels/naca0012_val_sa.html). Numerical comparator.
- **R5** · Wang, S.; Teng, Y.; Perdikaris, P. (2021). [Understanding and Mitigating Gradient Flow Pathologies in Physics-Informed Neural Networks](https://doi.org/10.1137/20M1318043). Numerical methodology.
- **R6** · Wu, C.; Zhu, M.; Tan, Q.; Kartha, Y.; Lu, L. (2023). [A comprehensive study of non-adaptive and residual-based adaptive sampling for physics-informed neural networks](https://arxiv.org/abs/2207.10289). Numerical methodology.
- **R7** · Eivazi, H.; Tahani, M.; Schlatter, P.; Vinuesa, R. (2022). [Physics-informed neural networks for solving Reynolds-averaged Navier–Stokes equations](https://doi.org/10.1063/5.0095270). Related RANS PINNs.
- **R8** · Rahaman, N.; Baratin, A.; Arpit, D.; Draxler, F.; Lin, M.; Hamprecht, F.; Bengio, Y.; Courville, A. (2019). [On the Spectral Bias of Neural Networks](https://proceedings.mlr.press/v97/rahaman19a.html). Network representation.
- **R9** · NVIDIA (2025). [PhysicsNeMo Sym — Two Equation Turbulent Channel](https://docs.nvidia.com/physicsnemo/25.11/physicsnemo-sym/user_guide/intermediate/two_equation_turbulent_channel.html). Framework and wall functions.
- **R10** · Sheldahl, R. E.; Klimas, P. C. (1981). [Aerodynamic characteristics of seven symmetrical airfoil sections through 180-degree angle of attack for use in aerodynamic analysis of vertical axis wind turbines](https://digital.library.unt.edu/ark:/67531/metadc1191254/). Historical reference provenance.
- **R11** · NVIDIA (versioned source). [Pinned PhysicsNeMo Sym airfoil example, commit 0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c](https://github.com/NVIDIA/physicsnemo-sym/tree/0c5f18c31d03d46ec0cc3ef4ccbf761a956dd38c/examples/airfoil_pinn). Upstream provenance.
