# Survey Design Audit and Methodology Verification Report

**Paper Title:** Financing Risk and Financial Constraints among Entrepreneurial Firms  
**Survey Dataset:** World Bank Enterprise Survey (WBES), India 2022 (`India-2022-full-data.dta`)  
**Output Directory:** `Corrected_Analysis/01_Survey_Design_Audit/`

---

## 1. Executive Summary & Verification of Official Sampling Methodology

### 1.1 The Primary Sampling Unit (PSU) and `idstd`
- **Official Documentation Finding:** The World Bank Enterprise Survey (WBES) India 2022 utilizes a **stratified simple random sampling** design. The sampling unit (Primary Sampling Unit, PSU) is the **individual formal private non-agricultural commercial establishment**.
- **Role of `idstd`:** In the WBES microdata, `idstd` is the globally unique, standardized establishment identifier ($N = 9,376$ unique integer values across 9,376 records). It is **not** a cluster identifier in a multi-stage geographic cluster sampling sense (e.g., villages, census blocks, or districts).
- **Survey Declaration Implication:** In complex survey analysis (`svyset` in Stata), specifying `idstd` as the PSU (or omitting the PSU argument so Stata defaults to treating each observation as a PSU) correctly treats each establishment as an independent primary sampling unit drawn within its stratum.

### 1.2 The Sampling Strata Variable (`strata`)
- **Official Construction:** The sampling frame is stratified based on a four-way cross-classification:
  $$\text{Stratum} = \text{Sampling Region (`a2`, 24)} \times \text{Industry Sector (`a4a`, 17)} \times \text{Size Group (`a6a`, 4 or 8)} \times \text{Panel Status (`panel`, 2)}$$
- **Variable Verification:** The variable `strata` in `India-2022-full-data.dta` encodes this exact 4-way stratification, generating **2,443 distinct strata** across the 9,376 enumerated establishments.
- **Component Variables:** The dataset also provides individual component stratification codes:
  - `stratificationregioncode`: 24 unique values (States / UTs).
  - `stratificationsectorcode`: 17 unique values (Sampling-frame sectors).
  - `stratificationsizecode`: 8 unique size classifications.
  - `stratificationpanelcode`: 2 unique values (Fresh cross-section vs. Panel re-contact).

### 1.3 Probability Weighting: `wmedian` vs. Alternatives
- **Weight Definitions:**
  - `wmedian`: Cross-sectional sampling weight based on median eligibility assumptions ($\sum = 1,928,953.62$; $\mu = 205.7331$; range = $1.0000$ to $2,806.3184$). This is the official WBES-recommended weight for standard cross-sectional econometric analysis.
  - `wstrict`: Weight based on strict eligibility assumptions ($\sum = 1,265,491.00$; $\mu = 134.9713$; range = $1.0000$ to $3,009.1335$).
  - `wweak`: Weight based on weak eligibility assumptions ($\sum = 2,072,646.00$; $\mu = 221.0587$; range = $1.0000$ to $2,951.8030$).
  - *(Note: `wstrong` does not exist in the official dataset or WBES standard nomenclature).*
- **Selection Decision:** `wmedian` is the correct and verified probability weight for all baseline population-weighted regressions. All weights are strictly positive ($\min \ge 1.0$), with zero missing values across the 9,376 establishments.

### 1.4 Resolution of Strata and Singleton Strata Discrepancies
Previous project reports cited slightly different counts for active strata and singleton strata. This audit definitively resolves the source of these differences:
- **Full Survey Dataset ($N = 9,376$):** There are **2,443 strata**, containing **898 singleton strata** ($n_h = 1$), 373 pair strata ($n_h = 2$), and 1,172 multi-unit strata ($n_h \ge 3$).
- **Model 1 Complete Cases (Sales DHS, Current Size $\ln(l1)$, $N = 8,750$):** There are **2,380 active strata** and **899 singleton strata**. The difference occurs because 63 strata were completely dropped due to item non-response across regressors, while certain pair strata ($n_h = 2$) lost one observation, converting them into singletons ($n_h = 1$).
- **Model 2 Complete Cases (Employment DHS, Baseline Size $\ln(l2)$, $N = 8,749$):** There are **2,381 active strata** and **901 singleton strata**.
- **Common Sample ($N = 8,742$):** There are **2,380 active strata** and **899 singleton strata**.

**Conclusion:** *The variation in reported strata counts is not an error; it is the natural consequence of estimating models on complete-case subsamples versus the full dataset.*

---

## 2. Comprehensive Survey-Design Variable Audit

### Table 1.1: Stratum Distribution Across Full Sample and Model Subsamples
| Sample / Model Specification | Sample Size ($N$) | Unique Establishments (`idstd`) | Unique PSUs | Active Strata | Singleton Strata ($n_h = 1$) | Pair Strata ($n_h = 2$) | Multi-Unit Strata ($n_h \ge 3$) | Min Stratum Size | Max Stratum Size | Sum of Weights (`wmedian`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Full Survey Dataset** | **9,376** | **9,376** | **9,376** | **2,443** | **898** | **373** | **1,172** | **1** | **110** | **1,928,953.62** |
| Sales DHS Valid Sample | 9,233 | 9,233 | 9,233 | 2,431 | 892 | 381 | 1,158 | 1 | 104 | 1,865,643.25 |
| Employment DHS Valid Sample | 9,205 | 9,205 | 9,205 | 2,431 | 896 | 379 | 1,156 | 1 | 104 | 1,858,035.62 |
| Sales Model A (Current $\ln(l1)$) | 8,750 | 8,750 | 8,750 | 2,380 | 899 | 384 | 1,097 | 1 | 99 | 1,777,913.12 |
| Sales Model B (Baseline $\ln(l2)$) | 8,766 | 8,766 | 8,766 | 2,382 | 898 | 384 | 1,100 | 1 | 98 | 1,784,278.50 |
| Emp Model Primary (Baseline $\ln(l2)$) | 8,749 | 8,749 | 8,749 | 2,381 | 901 | 381 | 1,100 | 1 | 98 | 1,778,742.00 |
| Emp Model Comparison (Current $\ln(l1)$) | 8,753 | 8,753 | 8,753 | 2,381 | 900 | 381 | 1,100 | 1 | 99 | 1,779,774.00 |
| Sales Common Sample | 8,742 | 8,742 | 8,742 | 2,380 | 899 | 384 | 1,097 | 1 | 98 | 1,776,502.00 |
| All Models Common Sample | 8,742 | 8,742 | 8,742 | 2,380 | 899 | 384 | 1,097 | 1 | 98 | 1,776,502.00 |

### Table 1.2: Audit of Sampling Weights
| Weight Variable | Eligibility Assumption | Valid N | Missing N | Minimum | Maximum | Mean | Sum of Weights | Non-Positive ($w \le 0$) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`wmedian`** | Median Eligibility (Primary) | 9,376 | 0 | 1.0000 | 2,806.3184 | 205.7331 | 1,928,953.62 | 0 |
| **`wstrict`** | Strict Eligibility (Lower Bound) | 9,376 | 0 | 1.0000 | 3,009.1335 | 134.9713 | 1,265,491.00 | 0 |
| **`wweak`** | Weak Eligibility (Upper Bound) | 9,376 | 0 | 1.0000 | 2,951.8030 | 221.0587 | 2,072,646.00 | 0 |

---

## 3. Official Stata Survey Declaration

To account for stratified simple random sampling with probability weighting and singleton strata in Stata, the verified survey declaration is:

```stata
svyset idstd [pweight=wmedian], strata(strata) singleunit(scaled)
```

### Why `singleunit(scaled)`?
In complex survey variance estimation (Taylor Series Linearization), stratum variance requires $(n_h - 1)$ degrees of freedom in the denominator. For singleton strata ($n_h = 1$), the denominator is zero. Stata's `singleunit(scaled)` option resolves this by scaling the variance contribution of each singleton stratum using the average variance across all multi-unit strata ($n_h \ge 2$). This is the standard, defensible econometric approach for large stratified enterprise surveys with granular strata.

### Critical Stata Syntax Rule
Declaring `svyset` alone does **not** adjust standard errors if standard regression commands (`regress`) are subsequently run. All survey-adjusted models must be explicitly prefixed with `svy:`:
```stata
svy: regress y x1 x2 ...
```
Running `regress y x1 x2 [pweight=wmedian], vce(robust)` produces Weighted Least Squares with Huber-White (HC1) robust standard errors, which adjusts for heteroskedasticity and unequal probabilities, but does **not** adjust for the 2,443 strata design effects.

---

## 4. Methodological Comparison: Survey Linearization vs. WLS-HC1

| Dimension | Complex Survey Linearization (`svy: regress`) | Weighted Least Squares with HC1 (`regress [pw=w], vce(robust)`) |
| :--- | :--- | :--- |
| **Point Estimates ($\hat{\beta}$)** | Identical WLS point estimates: $(X'WX)^{-1}X'Wy$ | Identical WLS point estimates: $(X'WX)^{-1}X'Wy$ |
| **Variance-Covariance Estimator** | Stratified Taylor Series Linearization with `singleunit(scaled)` | Huber-White sandwich estimator: $(X'WX)^{-1} \left(\sum w_i^2 e_i^2 x_i x_i'\right) (X'WX)^{-1}$ |
| **Stratum Adjustment** | Directly adjusts for between-stratum homogeneity and within-stratum variance across the 2,443 design strata | Assumes independent observations; does not model stratum boundaries |
| **Standard Error Magnitude** | Slightly larger (typically 10%–20% higher SEs due to the design effect and singleton scaling) | Moderately tighter standard errors |
| **Statistical Inferences** | Slightly more conservative p-values; preserves significance for key structural constraints | Slightly higher nominal significance levels |

**Final Recommendation:** *Report both estimators side by side. The survey-design-adjusted model serves as the authoritative design-consistent specification, while WLS-HC1 demonstrates that core empirical findings are robust to alternative variance structures.*

