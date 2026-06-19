# PETRA — Petroleum Engineering Training through Real-world AI
## Companion Colab Notebooks

**Book:** *Petroleum Production Engineering with Classical AI, Machine Learning, Neural Networks and Deep Learning*  
**Author:** Mansoor Zoveidavianpoor  
PhD · Chartered Petroleum Engineer (EI, UK) · SPE Member 3252576  
Senior Petroleum & Environmental Assessment Officer, DEECA, Victoria, Australia  

---

## How to Use This Repository

Every chapter of the book has one or more companion Google Colab notebooks.  
Click any **Open in Colab** badge below to open the notebook directly in your browser — no installation required. A free Google account is the only prerequisite.

The shared dataset (`data/synthetic_production_data.csv`) is used in Chapters 3–19. Instructions for loading it are in every notebook that needs it.

---

## Repository Structure

```
PETRA-PPE-AI/
│
├── README.md
│
├── data/
│   └── synthetic_production_data.csv      ← 20-well dataset (Chapters 3–19)
│
├── Chapter_01/
│   └── Notebook_1_0_Environment_Setup.ipynb
│
├── Chapter_02/
│   ├── Notebook_2_1_NumPy_Petroleum_Data.ipynb
│   ├── Notebook_2_2_Pandas_Production_History.ipynb
│   ├── Notebook_2_3_Plotting_Suite.ipynb
│   ├── Notebook_2_4_Decline_Curve_Fitter.ipynb
│   └── Notebook_2_5_Production_Dashboard.ipynb
│
├── Chapter_03/
│   ├── Notebook_3_1_Production_System_Calculator.ipynb
│   ├── Notebook_3_2_Well_Triage_Expert_System.ipynb
│   ├── Notebook_3_3_Nodal_Analysis_Solver.ipynb
│   ├── Notebook_3_4_Choke_Performance_Calculator.ipynb
│   └── Notebook_3_5_Facility_Constrained_Optimiser.ipynb
│
├── Chapter_04/
│   ├── Notebook_4_1_PVT_Correlation_Calculator.ipynb
│   ├── Notebook_4_2_ANN_PVT_Predictor.ipynb
│   ├── Notebook_4_3_ANN_vs_Standing_Comparison.ipynb
│   └── Notebook_4_4_ANFIS_PVT_Model.ipynb
│
├── Chapter_05/
│   ├── Notebook_5_1_Textbook_IPR_Calculator.ipynb
│   ├── Notebook_5_2_Feature_Engineering_IPR.ipynb
│   ├── Notebook_5_3_Linear_Polynomial_IPR_Regression.ipynb
│   ├── Notebook_5_4_SVR_IPR_Model.ipynb
│   ├── Notebook_5_5_Gaussian_Process_IPR.ipynb
│   ├── Notebook_5_6_ANN_IPR_Model.ipynb
│   └── Notebook_5_7_All_Model_IPR_Comparison.ipynb
│
├── Chapter_06/
│   ├── Notebook_6_1_Hagedorn_Brown_Pressure_Traverse.ipynb
│   ├── Notebook_6_2_TPR_Curve_Generator.ipynb
│   ├── Notebook_6_3_Pure_ML_Failure_Demo.ipynb
│   ├── Notebook_6_4_PINN_Tubing_Pressure.ipynb
│   ├── Notebook_6_5_PINN_vs_Correlation.ipynb
│   ├── Notebook_6_6_SHAP_Tubing_Variables.ipynb
│   └── Notebook_6_7_Ensemble_Correlation_Selector.ipynb
│
├── Chapter_07/
│   ├── Notebook_7_1_Nodal_Analysis_Optimisation.ipynb
│   ├── Notebook_7_2_Tubing_Size_Optimisation.ipynb
│   ├── Notebook_7_3_Differential_Evolution.ipynb
│   ├── Notebook_7_4_SHAP_Nodal_Analysis.ipynb
│   └── Notebook_7_5_Automated_Nodal_Engine.ipynb
│
├── Chapter_08/
│   ├── Notebook_8_1_Completion_Parameter_Calculator.ipynb
│   ├── Notebook_8_2_Type1_Fuzzy_Perforation_Selector.ipynb
│   ├── Notebook_8_3_Type2_Fuzzy_HF_Candidate_Selection.ipynb
│   └── Notebook_8_4_Fuzzy_vs_RandomForest.ipynb
│
├── Chapter_09/
│   ├── Notebook_9_1_Synthetic_Pressure_Data_Generator.ipynb
│   ├── Notebook_9_2_Horner_Analysis_Tool.ipynb
│   ├── Notebook_9_3_Log_Log_Diagnostic_Plots.ipynb
│   ├── Notebook_9_4_CNN_Flow_Regime_Classifier.ipynb
│   ├── Notebook_9_5_LSTM_Regime_Detector.ipynb
│   ├── Notebook_9_6_Transfer_Learning_New_Well.ipynb
│   ├── Notebook_9_7_Pressure_Data_Quality_Checker.ipynb
│   └── Notebook_9_8_Field_Case_Pre_Post_Acid.ipynb
│
├── Chapter_10/
│   ├── Notebook_10_1_AL_Suitability_Matrix.ipynb
│   ├── Notebook_10_2_Decision_Tree_AL_Selector.ipynb
│   ├── Notebook_10_3_RandomForest_AL_Selector.ipynb
│   ├── Notebook_10_4_XGBoost_AL_Selector.ipynb
│   └── Notebook_10_5_AL_Selection_Tool.ipynb
│
├── Chapter_11/
│   ├── Notebook_11_1_Gas_Lift_Performance_Curve.ipynb
│   ├── Notebook_11_2_Classical_Gas_Lift_Optimisation.ipynb
│   ├── Notebook_11_3_Gas_Lift_RL_Environment.ipynb
│   ├── Notebook_11_4_Q_Learning_Agent.ipynb
│   ├── Notebook_11_5_Multi_Well_Gas_Lift_Allocation.ipynb
│   └── Notebook_11_6_Method_Comparison_Dashboard.ipynb
│
├── Chapter_12/
│   ├── Notebook_12_1_Arps_Decline_Fitter.ipynb
│   ├── Notebook_12_2_Decline_Model_Classifier.ipynb
│   ├── Notebook_12_3_LSTM_Production_Forecaster.ipynb
│   ├── Notebook_12_4_Bayesian_Arps_PyMC.ipynb
│   ├── Notebook_12_5_Hybrid_Arps_LSTM.ipynb
│   └── Notebook_12_6_Multi_Well_Field_Forecast.ipynb
│
├── Chapter_13/
│   ├── Notebook_13_1_Monte_Carlo_Forecast.ipynb
│   ├── Notebook_13_2_Bayesian_Neural_Network.ipynb
│   ├── Notebook_13_3_Ensemble_Forecast.ipynb
│   ├── Notebook_13_4_Economic_Analysis_Tool.ipynb
│   └── Notebook_13_5_Oil_Price_Sensitivity_Dashboard.ipynb
│
├── Chapter_14/
│   ├── Notebook_14_1_Well_Problem_Dataset.ipynb
│   ├── Notebook_14_2_Feature_Engineering_Diagnosis.ipynb
│   ├── Notebook_14_3_XGBoost_Diagnostic_Classifier.ipynb
│   ├── Notebook_14_4_SHAP_Diagnostic_Explanation.ipynb
│   ├── Notebook_14_5_LIME_Local_Explanation.ipynb
│   ├── Notebook_14_6_Autoencoder_Anomaly_Detector.ipynb
│   ├── Notebook_14_7_Active_Learning_Surveillance.ipynb
│   └── Notebook_14_8_Well_Health_Dashboard.ipynb
│
├── Chapter_15/
│   ├── Notebook_15_1_Acid_Volume_Wormhole_Calculator.ipynb
│   ├── Notebook_15_2_Hydraulic_Fracture_Geometry.ipynb
│   ├── Notebook_15_3_Post_Stimulation_ML_Predictor.ipynb
│   ├── Notebook_15_4_Bayesian_Treatment_Design.ipynb
│   ├── Notebook_15_5_Pre_Treatment_Nodal_Analysis.ipynb
│   ├── Notebook_15_6_Stimulation_Economics.ipynb
│   └── Notebook_15_7_Field_Case_Acid_Stimulation.ipynb
│
├── Chapter_16/
│   ├── Notebook_16_1_Flow_Assurance_Dataset.ipynb
│   ├── Notebook_16_2_Autoencoder_Normal_Behaviour.ipynb
│   ├── Notebook_16_3_LSTM_Liquid_Loading_Detector.ipynb
│   ├── Notebook_16_4_Isolation_Forest_Wax_Detection.ipynb
│   ├── Notebook_16_5_Real_Time_Monitoring_Pipeline.ipynb
│   └── Notebook_16_6_Early_Detection_Economics.ipynb
│
├── Chapter_17/
│   ├── Notebook_17_1_VFM_Feature_Engineering.ipynb
│   ├── Notebook_17_2_RandomForest_VFM.ipynb
│   ├── Notebook_17_3_SVM_VFM.ipynb
│   ├── Notebook_17_4_ANN_VFM.ipynb
│   ├── Notebook_17_5_All_Model_VFM_Comparison.ipynb
│   ├── Notebook_17_6_VFM_Inference_Pipeline.ipynb
│   └── Notebook_17_7_Production_Monitoring_Dashboard.ipynb
│
├── Chapter_18/
│   ├── Notebook_18_1_Field_Optimisation_Formulation.ipynb
│   ├── Notebook_18_2_Genetic_Algorithm_Gas_Lift.ipynb
│   ├── Notebook_18_3_GP_Surrogate_Model.ipynb
│   ├── Notebook_18_4_NSGA2_Multi_Objective.ipynb
│   ├── Notebook_18_5_Bayesian_Workover_Scheduler.ipynb
│   └── Notebook_18_6_Method_Comparison.ipynb
│
└── Chapter_19/
    ├── Notebook_19_1_Digital_Twin_Data_Pipeline.ipynb
    ├── Notebook_19_2_Master_Production_Dashboard.ipynb
    ├── Notebook_19_3_Integrated_Field_Optimisation.ipynb
    ├── Notebook_19_4_Uncertainty_Scenario_Analysis.ipynb
    └── Notebook_19_5_Field_Performance_Report.ipynb
```

---

## Chapter Notebooks with Open-in-Colab Links

### Part 0 — Foundation

| Chapter | Notebook | Open in Colab |
|---|---|---|
| Ch. 1 | Environment Setup and First Engineering Calculations | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/YOUR_USERNAME/PETRA-PPE-AI/blob/main/Chapter_01/Notebook_1_0_Environment_Setup.ipynb) |
| Ch. 2 | NumPy for Petroleum Data | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/YOUR_USERNAME/PETRA-PPE-AI/blob/main/Chapter_02/Notebook_2_1_NumPy_Petroleum_Data.ipynb) |
| Ch. 2 | Pandas Production History | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/YOUR_USERNAME/PETRA-PPE-AI/blob/main/Chapter_02/Notebook_2_2_Pandas_Production_History.ipynb) |
| Ch. 2 | Production Data Dashboard (Capstone) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/YOUR_USERNAME/PETRA-PPE-AI/blob/main/Chapter_02/Notebook_2_5_Production_Dashboard.ipynb) |

### Part I — The Production System

| Chapter | Notebook | Open in Colab |
|---|---|---|
| Ch. 3 | Production System Calculator | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/YOUR_USERNAME/PETRA-PPE-AI/blob/main/Chapter_03/Notebook_3_1_Production_System_Calculator.ipynb) |
| Ch. 3 | Nodal Analysis Solver | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/YOUR_USERNAME/PETRA-PPE-AI/blob/main/Chapter_03/Notebook_3_3_Nodal_Analysis_Solver.ipynb) |

### Part II — Reservoir Deliverability

| Chapter | Notebook | Open in Colab |
|---|---|---|
| Ch. 5 | Gaussian Process IPR with Uncertainty Bands | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/YOUR_USERNAME/PETRA-PPE-AI/blob/main/Chapter_05/Notebook_5_5_Gaussian_Process_IPR.ipynb) |
| Ch. 5 | All-Model IPR Comparison Dashboard | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/YOUR_USERNAME/PETRA-PPE-AI/blob/main/Chapter_05/Notebook_5_7_All_Model_IPR_Comparison.ipynb) |

### Part IV — Well Testing (Deep Learning)

| Chapter | Notebook | Open in Colab |
|---|---|---|
| Ch. 9 | CNN Flow Regime Classifier | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/YOUR_USERNAME/PETRA-PPE-AI/blob/main/Chapter_09/Notebook_9_4_CNN_Flow_Regime_Classifier.ipynb) |
| Ch. 9 | Field Case — Pre/Post Acid Well Test | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/YOUR_USERNAME/PETRA-PPE-AI/blob/main/Chapter_09/Notebook_9_8_Field_Case_Pre_Post_Acid.ipynb) |

### Part V — Artificial Lift

| Chapter | Notebook | Open in Colab |
|---|---|---|
| Ch. 11 | Q-Learning Gas Lift Agent | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/YOUR_USERNAME/PETRA-PPE-AI/blob/main/Chapter_11/Notebook_11_4_Q_Learning_Agent.ipynb) |
| Ch. 11 | Multi-Well Gas Lift Allocation (JPSE 2019 benchmark) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/YOUR_USERNAME/PETRA-PPE-AI/blob/main/Chapter_11/Notebook_11_5_Multi_Well_Gas_Lift_Allocation.ipynb) |

### Part IX — Integration

| Chapter | Notebook | Open in Colab |
|---|---|---|
| Ch. 19 | Digital Twin — Master Dashboard | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/YOUR_USERNAME/PETRA-PPE-AI/blob/main/Chapter_19/Notebook_19_2_Master_Production_Dashboard.ipynb) |

---

## Shared Dataset

The file `data/synthetic_production_data.csv` contains 1,200 monthly production records for 20 synthetic oil wells. It is generated once in Notebook 1.0 and reused in all subsequent chapters.

**Load from GitHub (in any notebook, without downloading):**

```python
import pandas as pd

url = ('https://raw.githubusercontent.com/YOUR_USERNAME/'
       'PETRA-PPE-AI/main/data/synthetic_production_data.csv')
df = pd.read_csv(url)
print(df.shape)
```

**Columns:**

| Column | Unit | Description |
|---|---|---|
| well_id | — | Well identifier (WELL-01 to WELL-20) |
| month | month | Production month (1–60) |
| k_md | md | Formation permeability |
| h_ft | ft | Net pay thickness |
| p_r_psia | psia | Average reservoir pressure |
| mu_o_cp | cp | Oil viscosity |
| Bo_RB_STB | RB/STB | Oil formation volume factor |
| re_ft | ft | Drainage radius |
| skin_initial | — | Initial skin factor |
| extra_skin | — | Skin developed over time |
| b_arps | — | Arps decline exponent |
| Di_monthly | 1/month | Nominal decline rate |
| q_initial_STB_d | STB/day | Initial production rate (from Darcy's law) |
| J_STB_d_psi | STB/day/psi | Productivity index |
| al_method | — | Artificial lift method |
| q_oil_STB_d | STB/day | Monthly oil rate (with noise) |
| GOR_scf_STB | scf/STB | Gas-oil ratio |
| water_cut | fraction | Water cut (0–1) |

---

## Requirements

All notebooks run in **Google Colab** — no local installation required.

For local execution, install:

```bash
pip install numpy pandas matplotlib scipy scikit-learn plotly tensorflow pymc arviz xgboost shap lime scikit-fuzzy deap pymoo scikit-optimize modAL-python
```

Python 3.8 or higher required.

---

## Citation

If you use these notebooks in your research or teaching, please cite:

```
Zoveidavianpoor, M. (2026). Petroleum Production Engineering with Classical AI,
Machine Learning, Neural Networks and Deep Learning: A Hands-On Approach Using
Google Colab. Amazon KDP.
GitHub repository: https://github.com/YOUR_USERNAME/PETRA-PPE-AI
```

---

## Licence

MIT Licence — free to use, modify, and distribute with attribution.

See `LICENSE` for full terms.

---

## Contact

**Mansoor Zoveidavianpoor**  
mansoorz353@gmail.com  
LinkedIn: https://www.linkedin.com/in/mansoorzov/  
Google Scholar: https://scholar.google.com.my/citations?user=omgquxkAAAAJ
