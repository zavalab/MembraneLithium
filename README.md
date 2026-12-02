# Nanofiltration Membrane Performance Targets for Lithium Recovery from Produced Water and Geothermal Brine

## Overview
These notebooks compute the levelized cost of lithium (LCoLi) of a direct lithium extraction (DLE) train that combines lithium-selective adsorption (LADH) with a multistage nanofiltration (NF) cascade with full retentate recycle. Membrane performance (ion rejections, concentration polarization, membrane price and lifetime) and brine composition are treated as uncertain factors. Latin hypercube sampling and receiver operating characteristic (ROC) analysis then identify the membrane properties that most strongly decide whether a design is technically feasible and economically viable, and the measurement targets that experiments should resolve.

## Key Features
**Process model:**
* Stage-wise NF mass balances with retentate recycle to the LADH inlet
* Osmotic pressure from the Pitzer model (pyEQL), with a van't Hoff screening option
* Techno-economic analysis (capital, operating and membrane-replacement costs) giving the LCoLi

**Brines evaluated:**
* Salton Sea geothermal brine
* Produced water and general brines with sampled composition

**Uncertainty and targets:**
* Single-pass and multistage cascades, with constant and stage-wise drifting rejections
* Probabilities of feasibility and viability over the sampled designs
* ROC curves, AUC and Youden-index thresholds for membrane performance targets
* Random-forest feature importance (SI)

## Methodology
Design variables (water flux, recovery, element area) and uncertain factors (rejections, concentration polarization, membrane price and lifetime, brine composition) are sampled by Latin hypercube. Each sample is evaluated for the purity constraints (Li/Mg, Li/Ca ≥ 99 in the product) and for economic viability (LCoLi at or below the benchmark). Each candidate membrane property is then scored as a classifier of viability with ROC analysis, and the Youden-optimal thresholds become measurement targets.

## Reference
This code accompanies the paper:

Jadiel Lopez-Gonzalez, Rahul Sujanani, and Victor M. Zavala. "Nanofiltration Membrane Performance Targets for Lithium Recovery from Produced Water and Geothermal Brine." In preparation (2026).

**Authors:** Jadiel Lopez-Gonzalez, Rahul Sujanani, Victor M. Zavala
Department of Chemical & Biological Engineering, University of Wisconsin-Madison, 1415 Engineering Drive, Madison, WI 53706, USA
Corresponding author: victor.zavala@wisc.edu

## BibTeX
```bibtex
@article{lopezgonzalez2026membrane,
  title   = {{Nanofiltration membrane performance targets for lithium recovery from produced water and geothermal brine}},
  author  = {Lopez-Gonzalez, Jadiel and Sujanani, Rahul and Zavala, Victor M.},
  journal = {In preparation},
  year    = {2026}
}
```

## Contents

The repository holds the Jupyter notebooks that produce the data figures of the paper and the simulation results (CSV) they read. Each notebook is the final, documented version of the analysis code:

- Markdown cells give the governing equations (in the paper's notation) right before the code that implements them and explain what each result or figure shows and where it appears in the paper.
- Code variables follow the paper's notation (see the symbol table below).
- Saved cell outputs (tables and figures) are kept, so results can be read without re-running.

| Figure | Notebook | Data read | Run |
|---|---|---|---|
| 5 | `Single Unit Salton Sea exploration space/20260625_Pitzer_heatmaps_renamed_documented.ipynb` | `full_membrane_design_space_all_outputs_pyEQL.csv` | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/zavalab/MembraneLithium/blob/main/Single%20Unit%20Salton%20Sea%20exploration%20space/20260625_Pitzer_heatmaps_renamed_documented.ipynb) |
| 6 | `Single Unit Salton Sea exploration space/20260625_Pitzer_BasicStat_documented.ipynb` | `full_membrane_design_space_all_outputs_pyEQL.csv` | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/zavalab/MembraneLithium/blob/main/Single%20Unit%20Salton%20Sea%20exploration%20space/20260625_Pitzer_BasicStat_documented.ipynb) |
| 7 | `Single Unit general brine exploration/20260723_Pitzer_2Dheatmap2_documented.ipynb` | `full_membrane_design_space_all_outputs_pyEQL_feedbrine.csv` | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/zavalab/MembraneLithium/blob/main/Single%20Unit%20general%20brine%20exploration/20260723_Pitzer_2Dheatmap2_documented.ipynb) |
| 8 | `Multi Unit Const R/20261012_Tradeoff_MultiUnit_general_10k_Pitzer_documented.ipynb` | `general_lhs_results_pitzer.csv` | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/zavalab/MembraneLithium/blob/main/Multi%20Unit%20Const%20R/20261012_Tradeoff_MultiUnit_general_10k_Pitzer_documented.ipynb) |
| 9 | `Multi Unit Const R/20261012_economic_transition_histograms_Pitzer_documented.ipynb` | `general_lhs_results_pitzer.csv`, `general_lhs_stage_results_pitzer.csv` | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/zavalab/MembraneLithium/blob/main/Multi%20Unit%20Const%20R/20261012_economic_transition_histograms_Pitzer_documented.ipynb) |
| 10 | `Multi Unit Drift R/20261014_economic_transition_histograms_stageR_pitzer_documented.ipynb` | `general_lhs_results_stageR_pitzer.csv`, `general_lhs_stage_results_stageR_pitzer.csv` | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/zavalab/MembraneLithium/blob/main/Multi%20Unit%20Drift%20R/20261014_economic_transition_histograms_stageR_pitzer_documented.ipynb) |
| S1 | `Single Unit Salton Sea exploration space/20260625_RF_pyEQL_Pitzer_documented.ipynb` | `full_membrane_design_space_all_outputs_pyEQL.csv` | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/zavalab/MembraneLithium/blob/main/Single%20Unit%20Salton%20Sea%20exploration%20space/20260625_RF_pyEQL_Pitzer_documented.ipynb) |
| S2 | `Retentate Recycle Mass Balance/20261012_Recycle_LHS_LiMgCaRejections_Y_7_documented.ipynb` | none (generates its own seeded samples; runs in minutes) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/zavalab/MembraneLithium/blob/main/Retentate%20Recycle%20Mass%20Balance/20261012_Recycle_LHS_LiMgCaRejections_Y_7_documented.ipynb) |
| S3 | `Multi Unit Drift R/20261016_Li_conc_ratio_stageR_pitzer_documented.ipynb` | `general_lhs_results_stageR_pitzer.csv`, `general_lhs_stage_results_stageR_pitzer.csv` | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/zavalab/MembraneLithium/blob/main/Multi%20Unit%20Drift%20R/20261016_Li_conc_ratio_stageR_pitzer_documented.ipynb) |

Figures 1–4 are schematics drawn separately. The CSV files are the saved Latin hypercube results (10,000 samples per study) computed with the Pitzer model; regenerating them takes hours and is not needed to reproduce the figures.

## Running the notebooks

**Google Colab:** click a badge above (or at the top of a notebook). The first code cell clones this repository, installs `pyEQL` and `pyDOE3`, and changes into the notebook's folder; then run all cells. The repository is about 0.25 GB, so the clone takes a minute.

**Locally:**
```bash
git clone https://github.com/zavalab/MembraneLithium.git
cd MembraneLithium
pip install -r requirements.txt
jupyter lab
```
The Colab setup cell is skipped when run locally. Run each notebook from its own folder (Jupyter does this by default).

## Reproducibility

The notebooks read the saved simulation results, so re-running them reproduces the paper's figures exactly. The recycle notebook (Figure S2) seeds its own Latin hypercube samples (`seed=42`).

## Environment

Python 3.10+ with the packages in `requirements.txt` (`numpy`, `pandas`, `scipy`, `matplotlib`, `seaborn`, `scikit-learn`, `pyDOE3`, `pyEQL`). Any Python 3 kernel with these packages works.

## Symbols: code ↔ paper

Parameters use Greek names and variables Roman names, as in the paper.

| Code (documented notebooks) | Original code name | Paper | Meaning |
|---|---|---|---|
| `kappa` | `LADH_CX_Li` | κ | LADH lithium concentration factor |
| `sigma_Li_Na`, `sigma_Li_K`, `sigma_Li_Mg`, `sigma_Li_Ca` | `LADH_SF_Li*` | σ_Li/i | LADH selectivity factors |
| `R_Li`, …, `R_Ca` | same | R_i | apparent rejection |
| `CP_Li`, …, `CP_Ca` | same | CP_i | concentration polarization modulus |
| `J_w` | `Jw` | J_w | water flux (L m⁻² h⁻¹) |
| `Y` | same | Y | volume recovery |
| `Q_f`, `Q_p`, `Q_r` | `V_f`/`Q_feed`, `V_p`/`Q_perm`, `V_r`/`Q_ret` | Q_f, Q_p, Q_r | feed, permeate, retentate flowrates (L/h) |
| `C_f`, `C_Li_p`, `C_Li_m`, `C_Li_r`, `C_p`, `C_r`, `C_m` | `M_feed`, `M_Li_p`, `M_Li_s`, `M_Li_r`, `C_perm`, `C_ret`, `C_surf` | C_i,s | concentrations (mol/L); `C_f_gL` is the feed in g/L |
| `Pi_m`, `Pi_p`, `Delta_Pi` | `pi_surface`/`pi_s`, `pi_permeate`/`pi_p`, `delta_pi` | Π_m, Π_p, ΔΠ | osmotic pressures (bar) |
| `Delta_P` | `dP` | ΔP | applied pressure, ΔΠ + 10 bar |
| `alpha_m`, `pi_m`, `tau_m` | `Area_PNE`, `P_mem`, `L_mem` | α_m, π_m, τ_m | element area, price, lifetime |
| `A`, `N` | `area_m`/`area_m2`, `NE` | A, N | membrane area, number of elements |
| `eta`, `pi_p`, `omega`, `beta`, `lambda_m`, `lambda_L` | `pump_eff`, `FOB_ref`, `power_ref`, `scale_factor`, `material_factor`, `install_factor` | η, π_p, ω, β, λ_m, λ_L | pump-cost parameters, Lang factor |
| `theta_base`, `theta_ref` | `CEPCI_base`, `CEPCI_ref` | θ | CEPCI values |
| `W` | `power_pump` | W | pump power (kW) |
| `K_m`, `K_p`, `K` (`K_m_k`, `K_p_k` per stage) | `capex_nf`/`tot_capex_nf`, `capex_pump`/`tot_capex_pump`, `tot_capex` | K_m, K_p, K | capital costs |
| `O_m`, `O_e`, `O_L`, `O` | `nf_rep`, `elec_cost`, `lab_main`, `tot_opex` | O | operating costs |
| `phi`, `pi_e`, `delta`, `tau_p`, `xi` | `avail`, `kWh_cost`, `i_rate`, `n_life`, `CRF` | φ, π_e, δ, τ_p, ξ | availability, electricity price, discount rate, plant life, annualization factor |
| `m_dot_Li` | `li_prod` | ṁ_Li | lithium production (kg/y) |
| `LCoLi`, `LCoLi_Li` | `lcol_lce`, `lcol` | LCoLi | levelized cost ($/kg LCE; $/kg Li) |
| `pi_s` | `WATER_SOFTENING_COST` | π_s | softening cost ($/m³) |
| `y_Li`, `y_Li_global` | `li_yield_frac`, `global_yield` | y_Li | lithium yield |
| `SF_Li_Na`, …, `SF_Li_Ca` | `SF_LiNa`, … | SF_Li/i | NF separation factors |
| `R_g`, `T` | `R_gas`, `temp` | R_g, T | gas constant, temperature |

Helper variables renamed to free paper symbols: `eta_time` (progress-time estimate, was `eta`) and `beta_aa` (Anderson-acceleration damping, was `beta`).
