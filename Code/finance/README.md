# Financing Risk and Financial Constraints among Entrepreneurial Firms

**Empirical Research Repository & Replication Package**  
**Dataset:** World Bank Enterprise Survey (WBES), India 2022  
**Microdata:** `India-2022-full-data.dta` ($N = 9,376$ establishments, $K = 331$ variables)

---

## Executive Overview

This repository houses the complete empirical research workflow, econometric pipeline, variable audits, and locked publication deliverables for the study:

> **"Financing Risk and Financial Constraints among Entrepreneurial Firms"**

The project investigates how perceived financing obstacles and financing risk exposure relate to establishment employment and sales growth in formal Indian private enterprises. All empirical analyses have been audited end-to-end against the raw microdata, reconciling historical discrepancies in industry classification, sample counts, and survey cohort stability with zero remaining unverified items.

---

## Repository Architecture

```text
finac/
├── README.md                                           # Master repository documentation (this file)
│
├── dataset/                                            # Dedicated datasets folder (Unprocessed & Processed)
│   ├── README.md                                       # Documentation of datasets, schemas, and derivation logic
│   ├── unprocessed/                                    # Raw microdata directly exported from Stata
│   │   ├── India-2022-unprocessed-raw.csv              # Raw numerical codes (preserves special codes -9, -8, -7)
│   │   ├── India-2022-unprocessed-labeled.csv          # Categorical responses converted to human-readable text
│   │   └── India-2022-variable-labels.csv              # Dictionary mapping 331 variable names to question labels
│   └── processed/                                      # Cleaned & feature-engineered analytical datasets
│       ├── India-2022-processed-full.csv               # Full dataset (N = 9,376, 352 cols) with derived variables
│       ├── India-2022-processed-employment-sample.csv  # Primary employment regression sample (N = 8,749)
│       └── India-2022-processed-sales-sample.csv       # Primary sales regression comparison sample (N = 8,742)
│
├── [ROOT DATASETS & METADATA]
│   ├── India-2022-full-data.dta                        # Original WBES India 2022 Stata microdata (N = 9,376)
│   ├── India-2022-full-data.csv                        # Raw numeric CSV (preserves special codes -9, -8, -7)
│   ├── India-2022-full-data-labeled.csv                # Labeled CSV (human-readable categorical text)
│   ├── India-2022-full-data.xlsx                       # Native Excel workbook of the complete dataset
│   ├── India-2022-variable-labels.csv                  # Dictionary mapping 331 variable names to question labels
│   └── WBES_India2022_Data.zip                         # Source compressed microdata package
│
├── [RESEARCH BLUEPRINT & AUDIT REPORTS]
│   ├── Empirical_Research_Methodology_Blueprint_v2.md  # Comprehensive research methodology & design blueprint
│   ├── Corrected_Variable_Audit_Report.md              # Detailed variable audit and routing logic report
│   ├── Corrected_Data_Quality_Report.md                # Data quality, missing values, and sample restrictions audit
│   └── Corrected_Variable_Suitability_Table.xlsx       # Structured Excel variable classification table
│
├── Corrected_Analysis/                                 # Multi-stage corrected empirical pipeline
│   ├── 01_Survey_Design_Audit/                         # Sampling design, stratification, and weight verification
│   ├── 02_Employment_Model/                            # Primary DHS employment models and Stata replication
│   ├── 03_Sales_Model/                                 # DHS real sales models and price deflators
│   ├── 04_Combined_Report/                             # Interim consolidation reports
│   └── Final_Validation/
│       ├── Final_Consistency_Audit/                    # Intermediate consistency reconciliation tables
│       └── FINAL_LOCKED/                               # AUTHORITATIVE LOCKED PUBLICATION PACKAGE
│           ├── FINAL_RESEARCH_AUDIT_REPORT.md          # Definitive master audit and empirical findings report
│           ├── FINAL_VARIABLE_AND_MODEL_DICTIONARY.md  # Definitive variable, model, and survey design dictionary
│           ├── FINAL_MASTER_RESULTS.xlsx               # 10-tab master Excel workbook (unrounded numbers)
│           ├── FINAL_REPRODUCIBLE_ANALYSIS.py          # Standalone Python script replicating all results
│           ├── FINAL_RUN_LOG.txt                       # Detailed execution log and sample verifications
│           ├── Table1_Industry_Classification_42Divisions.csv
│           ├── Table2_k30_x_a20y_CrossTabulation_Full_and_Estimation.csv
│           ├── Table3_k30_Trend_Joint_and_Contrast_Tests.csv
│           ├── Table4_Standardized_Regression_Inference_Main_Models.csv
│           ├── Table5_Sales_Models_Exact_Differences.csv
│           ├── Table6_Firm_Size_Sensitivity_Analysis.csv
│           ├── Table7_Sampling_Weight_Sensitivity_Analysis.csv
│           ├── Table8_Fiscal_Cohort_Regressions.csv
│           ├── Table9_Cohort_Interaction_Model_and_Joint_Wald_Test.csv
│           └── Table10_Fiscal_Year_Recall_Distribution.csv
│
├── Financing_Risk_Results/                             # Visualization & early exploratory outputs
│   ├── Graphs/                                         # 10 publication-quality figures (PDF vector & 300 DPI PNG)
│   ├── Tables/                                         # Initial compiled descriptive and correlation tables
│   ├── Regression_Results/                             # Raw detailed regression outputs
│   └── Results_Summary.md                              # Exploratory summary report
│
└── research_audit/                                     # Archived audit documentation
```

---

## Core Empirical Findings

The locked results in [`FINAL_RESEARCH_AUDIT_REPORT.md`](Corrected_Analysis/Final_Validation/FINAL_LOCKED/FINAL_RESEARCH_AUDIT_REPORT.md) establish the following verified econometric facts:

1. **Threshold-Driven Penalty (Non-Monotonicity):**  
   Subjective access-to-finance obstacles (`k30`) exhibit a statistically discernible negative conditional association with employment growth **only at the extreme severity threshold**:
   $$\beta_{\text{Very Severe}} = -0.05401 \quad (\text{Survey } SE = 0.02285, p = 0.0181; \quad \text{HC1 } SE = 0.02081, p = 0.0095)$$
   Intermediate obstacle tiers show no statistically significant growth deficit relative to unconstrained firms:
   * Minor Obstacle: $\beta = -0.00977, p_{\text{svy}} = 0.5616$
   * Moderate Obstacle: $\beta = -0.01132, p_{\text{svy}} = 0.5097$
   * Major Obstacle: $\beta = -0.02516, p_{\text{svy}} = 0.1742$

2. **Insignificance of Linear Trend & Joint Obstacle Dummies:**  
   * The ordered linear trend across obstacle categories is **insignificant at the 5% level** under the complex survey design ($\beta_{\text{trend}} = -0.00934, p_{\text{svy}} = 0.0618$).
   * The joint multi-parameter Wald test across all four obstacle indicators fails to achieve significance at conventional levels ($\chi^2(4) = 7.276, \text{HC1 } p = 0.1220, \text{Survey } p = 0.1823$).
   * Adjacent category contrast tests (Moderate vs. Minor: $p = 0.9303$; Major vs. Moderate: $p = 0.4824$; Very Severe vs. Major: $p = 0.2463$) confirm that marginal severity steps do not yield incremental growth penalties.

3. **Resolution of Survey Cohort Stability:**  
   Sub-cohort regressions previously suggested an apparent divergence between FY 2020–21 ($\beta = -0.0274, p = 0.632$) and FY 2021–22 ($\beta = -0.0897, p = 0.0007$). A formal fully interacted pooled model proves that this divergence is driven purely by **sample size and statistical power** (only 51 firms reported Very Severe obstacles in FY 2020–21, inflating $SE$ to $0.0573$, versus 218 firms in FY 2021–22).
   $$\text{Joint Wald Test of Cohort Equality: } F(4, 6368) = 0.9020, \quad p = 0.4617$$
   We formally **fail to reject cohort equality**, confirming that the structural relationship between financing obstacles and growth did not differ significantly across interview cohorts.

4. **Industry Classification Reconciled:**  
   The dataset contains exactly **42 observed two-digit ISIC Rev. 4 divisions** (`isic2 = floor(d1a2_v4 / 100)`) spanning **218 unique four-digit codes**, summing to the full sample ($N = 9,376$). In all regressions, Division 10 (Manufacture of food products) serves as the omitted reference group, yielding **41 estimated industry dummy coefficients**.

---

## Deliverables & Documentation Index

| Deliverable | Location | Description |
| :--- | :--- | :--- |
| **Comprehensive Audit Report** | [`FINAL_RESEARCH_AUDIT_REPORT.md`](Corrected_Analysis/Final_Validation/FINAL_LOCKED/FINAL_RESEARCH_AUDIT_REPORT.md) | Authoritative final report containing discrepancy log, methods, and full narrative. |
| **Variable & Model Dictionary** | [`FINAL_VARIABLE_AND_MODEL_DICTIONARY.md`](Corrected_Analysis/Final_Validation/FINAL_LOCKED/FINAL_VARIABLE_AND_MODEL_DICTIONARY.md) | Detailed variable definitions, coding rules, reference groups, and survey design parameters. |
| **Master Excel Workbook** | [`FINAL_MASTER_RESULTS.xlsx`](Corrected_Analysis/Final_Validation/FINAL_LOCKED/FINAL_MASTER_RESULTS.xlsx) | Dedicated 10-tab master spreadsheet with all verified tables stored as native numbers. |
| **Master Replication Script** | [`FINAL_REPRODUCIBLE_ANALYSIS.py`](Corrected_Analysis/Final_Validation/FINAL_LOCKED/FINAL_REPRODUCIBLE_ANALYSIS.py) | Self-contained script replicating all statistical models directly from `India-2022-full-data.dta`. |
| **Execution Log** | [`FINAL_RUN_LOG.txt`](Corrected_Analysis/Final_Validation/FINAL_LOCKED/FINAL_RUN_LOG.txt) | Complete execution details, environment specifications, and sample reconciliations. |

---

## Replication Instructions

To reproduce all locked statistical tables, hypothesis tests, and master Excel workbook directly from the raw data:

### Prerequisites
* Python 3.10+ with `pandas`, `numpy`, `statsmodels`, `openpyxl`

### Execution
From the workspace root directory, run:
```bash
python Corrected_Analysis/Final_Validation/FINAL_LOCKED/FINAL_REPRODUCIBLE_ANALYSIS.py
```
The script will load `India-2022-full-data.dta`, verify all survey strata, PSUs, and post-stratification weights (`wweak`), estimate the WLS/HC1 and Taylor-series linearized complex survey models, execute all Wald and contrast tests, and export the 10 CSV tables, `FINAL_MASTER_RESULTS.xlsx`, and `FINAL_RUN_LOG.txt`.

---

## Methodological Note on Academic Interpretation

In compliance with empirical standards for cross-sectional enterprise surveys:
* All findings reflect **conditional associations** rather than causal effects.
* Retrospective recall, self-reported perception biases, and survivorship (the exit of failed firms prior to enumeration) are explicitly accounted for in the academic narrative.
