# NACA 0012 aerodynamics with physics-informed neural networks

How much can a predicted drag coefficient tell us about the flow around an airfoil? At Re = 10⁶ the standard k–ε run gives **CD = 0.006210**, close to the historical comparison value of 0.0065. Only **2.17%** of that drag comes from friction. On another saved field, changing the shear extraction changes the inferred friction share from **3.01% to 80.63%**. These cases motivate separate tests of geometry, pressure, skin friction and integrated forces.

[Methods and references](docs/method.md) · [Configuration matrix](results/matrix.csv) · [Surface diagnostics](results/forces.csv) · [Historical loads](results/historical.csv)

## Three comparisons that explain the study

**Can the residual objective recover wall stress?** Start with [fixed-section NS](models/NS/M02e/README.md), [standard k–ε](models/RANS/M03/README.md) and [wall functions](models/Wall/M06b/README.md). Their historical field steps are 200,000, 200,000 and 44,000. The last bar below uses friction velocity on the same wall-function field.

![Historical force comparison](figures/history_1000000.png)

**Where was the wall sampled?** The [corrected Ver1 case](models/RANS/M03C/README.md) still contains nominal boundary points inside the solid. The [offset comparison](models/Offset/M08b/README.md) explains how the normal sign can put a wall-law sample on the wrong side of the airfoil. The [guarded run](models/Offset/M09g/README.md) then tests the local wall coordinate.

![Wall coordinate history](figures/wall.png)

**Does a better pressure curve imply a better turbulent solution?** At Re = 6 × 10⁶, [M12](models/TMR/M12/README.md) follows much of the upper-surface pressure distribution. Its median Cf ratio to CFL3D–SA is about 0.0134. The paired 50,000-step [M16](models/TMR/M16/README.md) and [M17](models/TMR/M17/README.md) cases expose the difference between local residuals and global mass balance.

![Pressure and skin-friction distributions](figures/tmr_profiles.png)

## Study map

The 41 cases in the field and constraint archive cover 40 local source directories with saved predictions or constraint results. Two wall-monitor runs share an implementation directory. Each of those pages links the solver, base configuration, numerical evidence, field plots and comparison with a related case. Folder suffixes distinguish archived variants within a study family. The links follow the scientific questions. Exact historical ancestry is uncertain for some branches.

Two additional cases, [M18](models/TMR/M18/README.md) and [M19](models/TMR/M19/README.md), extend the comparison with M17 to 100,000 steps using training diagnostics. The peak far-field νₜ/ν falls from 981,492 to 18.30 with annealing, while mean near-field k remains close to 1e-12 in both runs. These cases are separate from the 41-case field tables because the archives lack spatial exports tied to that step.

~~~mermaid
flowchart LR
  NS["M01–02 · NS baselines"] --> K["M03–05 · k–ε trials"]
  K --> W["M06–07 · wall laws"]
  W --> O["M08–11 · offset and y⁺"]
  K --> C["M03C · corrected Ver1"]
  C --> T["M12 · TMR geometry"]
  T --> B12["M12b · uniform near-field weights"]
  T --> C12["M12C · relative turbulence BCs"]
  C12 --> D12["M12D · shifted softplus and adaptive PDE weights"]
  T --> W13["M13 · offset wall function"]
  T --> D["M15–17 · enlarged domain"]
  D --> V["M18 · Voronoi weighting"]
  V --> L["M19 · adaptive loss weights"]
~~~

### Navier–Stokes and Reynolds sweeps

| Case | Research question or change | Re | Saved evidence |
|---|---|---|---|
| [M01a](models/NS/M01a/README.md) | Parametric Adam baseline | 50,000 | Folder label 100000 |
| [M01b](models/NS/M01b/README.md) | Parametric BFGS branch | 50,000 | Unversioned inference |
| [M01c](models/NS/M01c/README.md) | Second baseline | 50,000 | Unversioned inference |
| [M01d](models/NS/M01d/README.md) | Exponential distance weights | 50,000 | Unversioned inference |
| [M01e](models/NS/M01e/README.md) | Boundary and momentum weights | 50,000 | Unversioned inference |
| [M01f](models/NS/M01f/README.md) | Continuity and momentum rebalancing | 50,000 | Folder label 100000 |
| [M01g](models/NS/M01g/README.md) | Reweighted BFGS branch | 50,000 | Unversioned inference |
| [M02a](models/NS/M02a/README.md) | Fixed section at Re 50,000 · shorter run | 50,000 | Unversioned inference |
| [M02b](models/NS/M02b/README.md) | Fixed section at Re 50,000 · longer run | 50,000 | Unversioned inference |
| [M02c](models/NS/M02c/README.md) | Low Reynolds number · 1,000 | 1,000 | Unversioned inference |
| [M02d](models/NS/M02d/README.md) | Reynolds sweep · 100,000 | 100,000 | Unversioned inference |
| [M02e](models/NS/M02e/README.md) | Reynolds sweep · one million | 1,000,000 | Unversioned inference |
| [M02f](models/NS/M02f/README.md) | Ambiguous ree4 archive | Unresolved (source 10⁶, folder ree4) | Unversioned inference |
| [M02g](models/NS/M02g/README.md) | Reynolds sweep · ten million | 10,000,000 | Unversioned inference |
| [M02h](models/NS/M02h/README.md) | Camber range at one million | 1,000,000 | Unversioned inference |

### Turbulence transport and corrected Ver1

| Case | Research question or change | Re | Saved evidence |
|---|---|---|---|
| [M03](models/RANS/M03/README.md) | Standard k–ε at one million | 1,000,000 | Unversioned inference |
| [M04a](models/RANS/M04a/README.md) | Boundary-weight trial | 1,000,000 | Unversioned inference |
| [M04b](models/RANS/M04b/README.md) | BFGS and distance weighting | 1,000,000 | Nonfinite export |
| [M04c](models/RANS/M04c/README.md) | Tight-field weighting trial | 1,000,000 | Unversioned inference |
| [M04d](models/RANS/M04d/README.md) | Multiple incidence angles | 1,000,000 | Unversioned inference |
| [M05](models/RANS/M05/README.md) | Coupled turbulence network at ten million | 10,000,000 | Unversioned inference |
| [M03C](models/RANS/M03C/README.md) | Corrected Ver1 · legacy geometry | 1,000,000 | Unversioned inference |

### Early wall functions and weighting

| Case | Research question or change | Re | Saved evidence |
|---|---|---|---|
| [M06a](models/Wall/M06a/README.md) | Early wall-law implementation | 1,000,000 | Unversioned inference |
| [M06b](models/Wall/M06b/README.md) | Explicit wall-distance node | 1,000,000 | Unversioned inference |
| [M06c](models/Wall/M06c/README.md) | 22C · unequal component penalties | 1,000,000 | Unversioned inference |
| [M06d](models/Wall/M06d/README.md) | 22D · tangential velocity enforcement | 1,000,000 | Unversioned inference |
| [M06e](models/Wall/M06e/README.md) | 22E · constant near-field weights | 1,000,000 | Unversioned inference |
| [M07a](models/Wall/M07a/README.md) | 22E · Fourier features | 1,000,000 | Unversioned inference |
| [M07b](models/Wall/M07b/README.md) | 22E · ten million | 10,000,000 | Unversioned inference |

### Wall geometry, sampling and optimization

| Case | Research question or change | Re | Saved evidence |
|---|---|---|---|
| [M08a](models/Offset/M08a/README.md) | Ver2 A · displaced wall | 1,000,000 | Near inference, far constraints |
| [M08b](models/Offset/M08b/README.md) | Ver2 B · reversed offset | 1,000,000 | Unversioned inference |
| [M08c](models/Offset/M08c/README.md) | Ver2 C · projected envelope | 1,000,000 | Unversioned inference |
| [M09u](models/Offset/M09u/README.md) | Ver2 D · unguarded monitor baseline | 1,000,000 | Constraint samples + wall monitors |
| [M09g](models/Offset/M09g/README.md) | Ver2 D · guarded wall coordinate | 1,000,000 | Unversioned inference + wall monitors |
| [M10](models/Offset/M10/README.md) | Ver3 · dynamic wall sampling | 1,000,000 | Constraint samples + wall monitors |
| [M11](models/Offset/M11/README.md) | Ver4 · gradient-based loss weighting | 1,000,000 | Constraint samples + wall monitors |

### Sharp trailing edge and large-domain tests

| Case | Research question or change | Re | Saved evidence |
|---|---|---|---|
| [M12](models/TMR/M12/README.md) | Sharp trailing edge · compact domain | 6,000,000 | Step 500000 |
| [M12b](models/TMR/M12b/README.md) | Uniform near-field PDE weights | 6,000,000 | Training setup · results pending |
| [M12C](models/TMR/M12C/README.md) | Relative free-stream turbulence residuals | 6,000,000 | Training setup · results pending |
| [M12D](models/TMR/M12D/README.md) | Shifted softplus and adaptive turbulence PDE weights | 6,000,000 | Training setup · results pending |
| [M13](models/TMR/M13/README.md) | Offset wall function · compact domain | 6,000,000 | Reported step 100000 · constraints |
| [M15](models/TMR/M15/README.md) | Large domain · adaptive sampling | 6,000,000 | Step 0 |
| [M16](models/TMR/M16/README.md) | Large domain · scaled turbulence | 6,000,000 | Step 50000 |
| [M17](models/TMR/M17/README.md) | Large domain · regional mean loss | 6,000,000 | Field at 50,000 · [diagnostics at 100,000](models/TMR/M17/README.md#training-results-at-100000-steps) |
| [M18](models/TMR/M18/README.md) | Large domain · Voronoi weighting | 6,000,000 | Step 100000 · diagnostics |
| [M19](models/TMR/M19/README.md) | Voronoi weighting · loss annealing | 6,000,000 | Step 100000 · diagnostics |

## Reading and reproducing the results

Run `python tools/verify.py` from the checkout to check links, solver fingerprints, field counts and recorded coefficient identities. With the original archive, `python tools/verify.py --archive PATH` also checks the VTP fingerprints. The [field plotting script](tools/plot_fields.py) accepts the same archive root. The study pages identify the selected exports by archive-relative path and hash. Training checkpoints and bulk output folders stay outside this repository.

### Reproduction example

Use Python 3.10 or later for the checks. The archive path is the parent of the original `giannakos/` directory. Only the last two commands require the archive, NumPy, Matplotlib and Pillow.

~~~sh
python tools/verify.py
python tools/plot_fields.py --archive PATH --check-only
python tools/plot_fields.py --archive PATH --case M03C --output reproduced
~~~

The verifier checks the historical drag decompositions and recomputes the two-sided pressure and skin-friction errors for M12, M16 and M17 from the published CSV files. The archive check reads 6,275,000 field values. It includes the failed M04b export, where all 200,000 values are nonfinite.

Source lineage and documentation conventions follow [PINNs_old_testing](https://github.com/georgios-giannakos/PINNs_old_testing) and [PINNs-for-turbulent-aerodynamics](https://github.com/georgios-giannakos/PINNs-for-turbulent-aerodynamics). The M13 page identifies its pinned solver revision and separately supplied constraint exports. The local research archive supplies the earlier cases. NVIDIA-derived files retain their headers. See [Apache 2.0 terms](LICENSE-APACHE-2.0).
