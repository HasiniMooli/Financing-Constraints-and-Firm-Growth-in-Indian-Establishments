# Dataset Directory Reference

**Project:** Financing Risk and Financial Constraints among Entrepreneurial Firms  
**Source:** World Bank Enterprise Survey (WBES), India 2022  
**Original Microdata:** `India-2022-full-data.dta` ($N = 9,376$ establishments, $K = 331$ variables)

---

## Directory Overview

This directory organizes the study data into two distinct tiers: **Unprocessed (Raw)** survey microdata and **Processed (Engineered & Filtered)** empirical analysis datasets.

```text
dataset/
├── README.md                                             # This reference guide
│
├── unprocessed/                                          # Raw microdata directly exported from Stata
│   ├── India-2022-unprocessed-raw.csv                    # Raw numerical codes (preserves special codes -9, -8, -7)
│   ├── India-2022-unprocessed-labeled.csv                # Text labels for categorical responses (human-readable)
│   └── India-2022-variable-labels.csv                    # Mapping of all 331 variable names to question labels
│
└── processed/                                            # Cleaned and feature-engineered analytical datasets
    ├── India-2022-processed-full.csv                     # Full dataset (N = 9,376, 352 columns) with derived variables
    ├── India-2022-processed-employment-sample.csv        # Primary employment regression sample (N = 8,749)
    └── India-2022-processed-sales-sample.csv             # Primary sales regression common comparison sample (N = 8,742)
```

---

## 1. Unprocessed Data (`dataset/unprocessed/`)

1. **`India-2022-unprocessed-raw.csv`**
   * **Dimensions:** 9,376 rows $\times$ 331 columns
   * **Encoding:** Numeric codes exactly as provided in the official World Bank `.dta` file.
   * **Missing Codes:** Retains negative integers (`-9` = Don't Know, `-8` = Refusal, `-7` = Not Applicable, `-6` to `-3` = Skip routing).

2. **`India-2022-unprocessed-labeled.csv`**
   * **Dimensions:** 9,376 rows $\times$ 331 columns
   * **Encoding:** Categorical values converted to descriptive English text labels (e.g., "No obstacle", "Sole proprietorship", "Yes", "No") for easy viewing in spreadsheets.

3. **`India-2022-variable-labels.csv`**
   * **Dimensions:** 331 rows $\times$ 3 columns
   * **Contents:** Complete dictionary mapping `variable_name`, `variable_label` (official question prompt), and `has_value_labels`.

---

## 2. Processed Data (`dataset/processed/`)

All processed datasets convert negative missing codes to `NaN` and include 21 engineered analytical variables:

### Key Engineered Variables Added
* **DHS Growth Rates:**
  * `emp_dhs`: Davis-Haltiwanger-Schuh (DHS) permanent employment growth ($[-2, +2]$).
  * `sales_dhs`: DHS real sales growth ($[-2, +2]$), deflated using RBI WPI (manufacturing) and CPI (services).
* **Financing & Credit Indicators:**
  * `k30`: Access to finance obstacle Likert scale (0 = None, 1 = Minor, 2 = Moderate, 3 = Major, 4 = Very Severe).
  * `k30_minor`, `k30_moderate`, `k30_major`, `k30_verysevere`: Binary obstacle dummy indicators.
  * `bank_credit`: Active bank loan or overdraft/credit line ($k8 == 1$).
  * `personal_loan`: Personal loan taken for business activities ($k15d == 1$).
* **Size & Age Controls:**
  * `log_l1`: Natural log of endline employment $\ln(l1)$.
  * `log_l2`: Natural log of baseline employment $\ln(l2)$.
  * `size_cat_l2`: Baseline size bins (`Micro (0-4)`, `Small (5-19)`, `Medium (20-99)`, `Large (100+)`).
  * `firm_age`: Establishment age ($a20y - b5$).
  * `firm_age_sq`: Age squared.
* **Governance, Transparency & Demographics:**
  * `owner_manager`: Principal owner is top manager ($b3a == 1$).
  * `female_owner`: Female ownership participation ($b4 == 1$).
  * `female_manager`: Female top manager ($b7a == 1$).
  * `quality_cert`: Internationally recognized quality certification ($b8 == 1$).
  * `external_audit`: Annual financial statements certified by external auditor ($k21 == 1$).
  * `exporter`: Direct exporter ($d3c > 0$).
* **Fixed Effects & Temporal Identifiers:**
  * `isic2`: Two-digit ISIC Rev. 4 division (`floor(d1a2_v4 / 100)`), 42 observed divisions.
  * `fy2022`: Survey interview cohort indicator ($1 = \text{FY 2021-22}, 0 = \text{FY 2020-21}$).

### Processed Datasets Available
1. **`India-2022-processed-full.csv`**
   * **Dimensions:** 9,376 rows $\times$ 352 columns
   * Full surveyed establishment population with all engineered features.
2. **`India-2022-processed-employment-sample.csv`**
   * **Dimensions:** 8,749 rows $\times$ 352 columns
   * Restricted to complete cases with $l2 > 0$ and valid covariates used in the primary employment regressions.
3. **`India-2022-processed-sales-sample.csv`**
   * **Dimensions:** 8,742 rows $\times$ 352 columns
   * Common comparison sample with valid deflated sales growth and controls.
