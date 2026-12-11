# Corrected Data Quality, Routing Logic, and Econometric Sample Assessment Report

**Research Project Title:** *Financing Risk and Financial Constraints among Entrepreneurial Firms*  
**Dataset Reference:** World Bank Enterprise Survey (WBES), India 2022 (`India-2022-full-data.dta`)  
**Target Unit of Analysis:** Formal Private Non-Agricultural Commercial Establishments ($N = 9,376$)  
**Report Focus:** Missing data mechanisms, conditional routing logic, outlier distributions, sub-sample shrinkage, and complex survey design diagnostics.  
**Report Status:** Authoritative Corrected Quality Audit (Reconciled from Raw Microdata)

---

## 1. Executive Summary of Data Quality Findings

This report delivers an exhaustive, microdata-verified econometric assessment of the data quality, missing data mechanisms, routing skip patterns, and distributional properties of the WBES India 2022 dataset.

### Key Quality Findings:
1. **Zero Row-Level Duplicates & Clean Primary Keys:** The dataset contains exactly 9,376 unique establishments with 0 duplicate rows. Both `idstd` (standardized firm ID) and `id` (survey ID) are 100% unique primary keys.
2. **Dominance of Structural Routing Skips:** Over 90% of missing cells in the dataset are **legitimate structural filter skips** governed by CAPI computer-assisted routing (e.g., non-borrowers skipped past loan balance questions; cash-only firms skipped past customer payment delay questions). Conflating structural skips with item non-response in earlier reports introduced artificial missingness concerns.
3. **Substantive Non-Response Concentration:** Outright refusals (`-8`) are extremely rare (<1% overall) but concentrate in sensitive balance sheet questions:
   - Variable `k15c` (Outstanding debt balance) has **80 refusals** (7.83% of eligible borrowers).
   - Variable `COVk15` (Pre-pandemic debt balance) has **79 refusals** (7.73% of eligible borrowers).
   - General uncertainty (`-9` Don't know) is highest in subjective obstacle questions (`k15d`: 287 cases; `k16`: 174 cases; `k17`: 193 cases).
4. **Resolution of Growth Rate Explosions via DHS Metric:** Evaluating standard percentage growth rates $rac{Y_t - Y_{t-k}}{Y_{t-k}}$ on raw data produced catastrophic outliers (Sales growth Max = $+13,536\%$, Kurtosis = **6,198.83**; Employment growth Max = $+3,233\%$, Kurtosis = **1,562.48**). Implementing the **Davis-Haltiwanger-Schuh (DHS) symmetric growth rate** bounds all growth within $[-2, +2]$, preserves establishments with zero baseline values ($N=3$ for sales, $N=4$ for employment), and brings kurtosis down to **6.87** and **11.42**, respectively.
5. **Severe Sub-Sample Shrinkage & Selection Hazards:** Critical financial risk variables exist only for narrow sub-samples:
   - Credit application outcomes (`k20a1`) are observed for only **572 establishments** (6.10% of total sample; 55 rejections). Heckman selection is exploratory and statistically fragile due to rare-event bias and the absence of a verified exclusion restriction.
   - Outstanding debt balances (`k15c`) are observed for **913 establishments** (9.74% of total sample). A Two-Part Model is preferred over Tobit. The 109 missing borrower balances must never be converted to zero.
   - Realized operational liquidity problems (`IND17`) are observed for **1,515 establishments** (16.16% of total sample; 884 distress cases). The unconditional composite covers **9,345 establishments** (884 with liquidity problems; 8,461 with zero liquidity problems; 31 excluded as missing).
6. **The 898 Singleton Strata Verification:** Out of 2,443 strata in `strata`, **898 strata contain only a single establishment ($n_h = 1$)**. Analysis confirms these singletons are genuine artifacts of the high-dimensional 4-way stratification scheme (Region $	imes$ Sector $	imes$ Size $	imes$ Panel). Standard survey variance routines will fail unless single-unit handling (`singleunit(scaled)` in Stata) is explicitly specified.

---

## 2. Missing Data Mechanisms: Structural Skips vs. Substantive Non-Response

### 2.1 Structural Filter Skips (System Missing / NaNs)
Structural filter skips occur when a respondent is legitimately bypassed past a question because a prior screening condition was not met. In Stata, these are stored as System Missing (`.` or `NaN`).

- **`k15b` (Number of loans):** **8,283 structural skips** because 8,169 firms answered `k8 == 2` (No loan) and 114 answered `k8 == -9` (Don't know).
- **`k15c` (Debt balance):** **8,354 structural skips** because 8,283 firms were skipped by `k8` and an additional 71 firms answered `-9` on `k15b`.
- **`k17` (Reason not applying):** **853 structural skips** because 679 firms applied for a loan (`k16 == 1`) and 174 answered `k16 == -9`.
- **`k20a1` (Application outcome):** **8,697 structural skips** because 8,523 firms did not apply for a loan (`k16 == 2`) and 174 answered `k16 == -9`.
- **`IND16` (Customer payment delays):** **6,112 structural skips** because 6,083 firms sell only for cash (`IND14 == 2`) and 29 answered `IND14 == -9`.
- **`IND17` (Liquidity problems from delays):** **7,859 structural skips** because 6,112 firms do not sell on credit and 1,747 trade credit lenders faced no payment delays (`IND16 == 2`).

### 2.2 Substantive Non-Response (Negative Survey Codes)
Substantive non-response occurs when an eligible respondent refuses to answer or cannot provide the requested figure:
- **`-9` (Don't Know):** Reflects respondent uncertainty regarding quantitative accounting values or firm environment perceptions.
- **`-8` (Refusal):** Reflects respondent refusal to disclose sensitive financial information (debt balances).
- **`-7` (Not in Business / Does Not Apply):** Indicates that the establishment was not legally operating during the reference period (e.g., 3 years ago for $n3$ and $l2$).
- **`-6` (Still in Process):** Indicates that a loan application has been formally submitted but has not received a credit committee decision.

| Variable Name | Total $N$ | Eligible $N$ | Filter Skips (System NaN) | Refusals (`-8`) | Don't Know (`-9`) | Not in Bus. (`-7`) | In Process (`-6`) | Valid Substantive $N$ | Substantive Response Rate |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`k8`** | 9,376 | 9,376 | 0 | 0 | 114 | 0 | 0 | **9,262** | 98.78% |
| **`k16`** | 9,376 | 9,376 | 0 | 0 | 174 | 0 | 0 | **9,202** | 98.14% |
| **`k17`** | 9,376 | 8,523 | 853 | 0 | 193 | 0 | 0 | **8,330** | 97.74% |
| **`k20a1`** | 9,376 | 679 | 8,697 | 0 | 21 | 0 | 86 | **572** | 84.24% |
| **`k30`** | 9,376 | 9,376 | 0 | 0 | 10 | 18 | 0 | **9,348** | 99.70% |
| **`k15b`** | 9,376 | 1,093 | 8,283 | 0 | 71 | 0 | 0 | **1,022** | 93.50% |
| **`k15c`** | 9,376 | 1,022 | 8,354 | 80 | 29 | 0 | 0 | **913** | 89.33% |
| **`k15d`** | 9,376 | 9,376 | 0 | 0 | 287 | 0 | 0 | **9,089** | 96.94% |
| **`COVk15`** | 9,376 | 1,022 | 8,354 | 79 | 23 | 1 | 0 | **919** | 89.92% |
| **`IND14`** | 9,376 | 9,376 | 0 | 0 | 29 | 0 | 0 | **9,347** | 99.69% |
| **`IND16`** | 9,376 | 3,264 | 6,112 | 0 | 0 | 0 | 0 | **3,264** | 100.00% |
| **`IND17`** | 9,376 | 1,517 | 7,859 | 0 | 2 | 0 | 0 | **1,515** | 99.87% |
| **`d2`** | 9,376 | 9,376 | 0 | 0 | 21 | 0 | 0 | **9,355** | 99.78% |
| **`n3`** | 9,376 | 9,376 | 0 | 0 | 23 | 118 | 0 | **9,235** | 98.50% |
| **`l1`** | 9,376 | 9,376 | 0 | 0 | 52 | 0 | 0 | **9,324** | 99.45% |
| **`l2`** | 9,376 | 9,376 | 0 | 0 | 21 | 121 | 0 | **9,234** | 98.49% |
| **`b5`** | 9,376 | 9,376 | 0 | 0 | 8 | 0 | 0 | **9,368** | 99.91% |

---

## 3. Structural Routing Flowcharts

### 3.1 Formal Debt & Leverage Module
```
[ALL ESTABLISHMENTS] (N = 9,376)
  │
  ├── k8: Has Loan or Line of Credit?
  │     ├── Yes: 1,093 (11.66%)  ───────────────────────┐
  │     ├── No:  8,169 (87.13%)  ──> Legitimate Skip   │
  │     └── DK:    114 (1.22%)   ──> Item Non-Response │
  │                                                    ▼
  │                                      [BORROWING FIRMS] (N = 1,093)
  │                                        │
  │                                        ├── k15b: Number of Loans/Lines?
  │                                        │     ├── Valid Count (1 to 12): 1,022 (93.50%) ──┐
  │                                        │     └── DK (-9): 71 (6.50%) ──> Skip            │
  │                                        │                                                 ▼
  │                                        │                                   [VALID LOAN REPORTING] (N = 1,022)
  │                                        │                                     │
  │                                        │                                     ├── k15c: Outstanding Debt Balance (INR)
  │                                        │                                     │     ├── Valid Amount: 913 (89.33%)
  │                                        │                                     │     │     ├─ Zero balance: 26
  │                                        │                                     │     │     └─ Positive: 887 (Median: ₹8.5M)
  │                                        │                                     │     ├── Refusal (-8): 80 (7.83%)
  │                                        │                                     │     └── DK (-9): 29 (2.84%)
  │                                        │                                     │
  │                                        │                                     └── COVk15: Debt Balance on Jan 1, 2020
  │                                        │                                           ├── Valid Amount: 919 (89.92%)
  │                                        │                                           │     ├─ Zero balance: 70
  │                                        │                                           │     └─ Positive: 849 (Median: ₹6.0M)
  │                                        │                                           ├── Refusal (-8): 79 (7.73%)
  │                                        │                                           ├── DK (-9): 23 (2.25%)
  │                                        │                                           └── Not in business (-7): 1 (0.10%)
```

### 3.2 Credit Application & Borrower Discouragement Module
```
[ALL ESTABLISHMENTS] (N = 9,376)
  │
  ├── k16: Applied for New Loan in Last FY?
  │     ├── Yes:   679 (7.24%)  ────────────────────────┐
  │     ├── No:  8,523 (90.90%) ──────────┐             │
  │     └── DK:    174 (1.86%)            │             │
  │                                       ▼             ▼
  │                      [NON-APPLICANTS] (N = 8,523)  [APPLICANTS] (N = 679)
  │                        │                             │
  │                        ├── k17: Main Reason?         ├── k20a1: Application Outcome?
  │                        │     ├── Valid: 8,330        │     ├── Approved in full: 343 (50.52%)
  │                        │     │     ├─ No need: 5,386 │     ├── Approved in part: 149 (21.94%)
  │                        │     │     ├─ Discouraged:   │     ├── Rejected:          55 (8.10%)  <-- CREDIT DENIED
  │                        │     │     │    2,397        │     ├── Withdrawn:         25 (3.68%)
  │                        │     │     └─ Other: 547     │     ├── Still in process:  86 (12.67%)
  │                        │     └── DK (-9): 193        │     └── DK (-9):           21 (3.09%)
```

### 3.3 Trade Credit & Operational Liquidity Problems Module
```
[ALL ESTABLISHMENTS] (N = 9,376)
  │
  ├── IND14: Sells Goods or Services on Credit?
  │     ├── Yes: 3,264 (34.81%)  ───────────────────────┐
  │     ├── No:  6,083 (64.88%)  ──> Legitimate Skip   │
  │     └── DK:     29 (0.31%)   ──> Excluded Missing  │
  │                                                    ▼
  │                                      [TRADE CREDIT LENDERS] (N = 3,264)
  │                                        │
  │                                        ├── IND16: Faced Customer Payment Delays?
  │                                        │     ├── Yes: 1,517 (46.48%) ───────────────┐
  │                                        │     ├── No:  1,747 (53.52%) ──> Skip       │
  │                                        │     └── DK:      0 (0.00%)                 │
  │                                        │                                            ▼
  │                                        │                               [FACED DELAYS] (N = 1,517)
  │                                        │                                 │
  │                                        │                                 ├── IND17: Delays Caused Liquidity Problems?
  │                                        │                                 │     ├── Yes: 884 (58.27%) <-- LIQUIDITY PROBLEMS
  │                                        │                                 │     ├── No:  631 (41.60%)
  │                                        │                                 │     └── DK (-9): 2 (0.13%) ──> Excluded Missing
```

---

## 4. Distributional Diagnosis: Outliers, Leverage, and the DHS Metric

### 4.1 Evaluation of Growth Metrics and OLS Normality Properties
1. **Clarification of OLS Properties:**
   - Under Gauss-Markov, OLS requires spherical errors (homoskedasticity, no autocorrelation) and zero conditional mean for unbiasedness and efficiency (BLUE). Normality of the dependent variable is **not required**.
   - Under the Central Limit Theorem ($N > 9,000$), test statistics are asymptotically normally distributed regardless of error normality.
2. **The True Hazard of Percentage Growth:**
   - Standard percentage growth $rac{Y_t - Y_{t-k}}{Y_{t-k}}$ yields extreme right-tail blowups (Sales growth Max = $+13,536\%$, Kurtosis = **6,198.83**; Employment growth Max = $+3,233\%$, Kurtosis = **1,562.48**).
   - These extreme points exert **disproportionate leverage**, causing OLS regression slopes to be dominated by a tiny handful of establishments.
3. **The DHS Remedy:**
   - Davis-Haltiwanger-Schuh (DHS) growth is bounded within $[-2, +2]$, symmetric around zero, and naturally accommodates zero baselines ($Y_{t-k}=0 \implies 	ext{DHS}=+2.0$), bringing sales kurtosis down to **6.87** and employment kurtosis down to **11.42**.
   - Standard regression diagnostics (Cook's distance, DFITs, robust standard errors) remain necessary even with DHS growth.

| Variable / Metric | Raw $N$ | Valid $N$ | Mean | Std. Dev. | Median | 99th % | Max | Skewness | Kurtosis | Recommended Operationalization |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Annual Sales (`d2`, INR)** | 9,376 | 9,355 | ₹683.4M | ₹3.56B | ₹60.05M | ₹9.18B | ₹50.72B | 8.16 | 82.35 | Natural log: $\ln(d2)$ |
| **Sales Growth (Standard)** | 9,235 | 9,230 | +15.11% | 1.556 | +6.67% | +287.5% | +13,536% | **72.49** | **6,198.83** | **Unusable for OLS due to extreme leverage** |
| **Sales DHS Growth** | 9,235 | 9,233 | +0.0690 | 0.284 | +0.0647 | +0.941 | +2.000 | **0.1868** | **6.87** | **Primary Regression Metric** |
| **Employees (`l1`, Count)** | 9,376 | 9,324 | 91.5 | 864.8 | 33.0 | 750.0 | 60,000 | 52.48 | 3,365.2 | Natural log: $\ln(l1)$ |
| **Emp Growth (Standard)** | 9,234 | 9,201 | +6.99% | 0.552 | 0.00% | +114.3% | +3,233% | **31.67** | **1,562.48** | **Unusable for OLS due to extreme leverage** |
| **Emp DHS Growth** | 9,234 | 9,205 | +0.0302 | 0.226 | 0.0000 | +0.727 | +2.000 | **0.8553** | **11.42** | **Primary Regression Metric** |
| **Debt Balance (`k15c`, INR)** | 1,022 | 913 | ₹313.2M | ₹5.99B | ₹8.50M | ₹2.50B | ₹175.0B | 27.65 | 794.7 | Two-Part Model (Part 1: $k8$; Part 2: $\ln(k15c)$) |
| **Pre-COVID Debt (`COVk15`)** | 1,022 | 919 | ₹214.3M | ₹3.81B | ₹6.00M | ₹1.80B | ₹110.0B | 26.69 | 747.8 | $\ln(	ext{COVk15} + 1)$ |

---

## 5. Sub-Sample Shrinkage and Econometric Selection Hazards

### 5.1 Credit Denial / Loan Rejection (`k20a1`)
- Out of 9,376 establishments, only 679 applied for a loan (`k16 == 1`).
- Of these, 86 applications were pending (`-6`), 21 were "Don't know" (`-9`), and 25 were withdrawn.
- This leaves only **547 resolved applications**, among which **55 were rejected** (10.05% of resolved applications; 0.59% of total sample).
- **Hazard:** With only 55 denial events (rare event), estimating a Heckman Selection Probit is **exploratory and econometrically fragile**.
- **The Exclusion Restriction Hurdle:** A valid Heckman selection model requires an instrument that predicts the firm's decision to apply for a loan (`k16`) but does not independently affect the bank's rejection decision (`k20a1`). In the absence of a defensible exclusion restriction, the model is identified purely through the non-linearity of the inverse Mills ratio, which induces severe collinearity and uninterpretable standard errors. Baseline models should estimate standard Probit with Firth penalized likelihood on resolved applicants.

### 5.2 Outstanding Debt Balances (`k15c`)
- Debt balance is observed only for **913 borrowing firms** with reported balances.
- **Two-Part Model as Preferred Specification:**
  - Part 1: Probit/Logit modeling formal credit participation (`k8 == 1`).
  - Part 2: OLS modeling continuous $\ln(k15c)$ among positive borrowers ($N = 887$).
- **Tobit Limitations:** Tobit forces identical variables to govern borrowing participation and debt amounts with proportional coefficients.
- **Zero-Imputation Assumptions:** Imputing zero debt to non-borrowers (`k8 == 2`, $N = 8,169$) assumes voluntary zero debt demand, which conflates unconstrained non-borrowers with credit-rationed firms.
- **Strict Data Integrity Rule:** The **109 missing borrower balances (80 refusals, 29 DKs) must NEVER be converted to zero**. Converting them to zero would falsely classify active, leveraged borrowers as debt-free.

### 5.3 Trade Credit Liquidity Problems (`IND17`)
- **Category Arithmetic Correction:**
  - `IND17 == 1` (Faced liquidity problems from customer delays): **884 establishments**.
  - `IND17 == 2` (Faced delays, but NO liquidity problems): **631 establishments**.
  - `IND16 == 2` (Sells on credit, faced NO payment delays): **1,747 establishments**.
  - `IND14 == 2` (Does not sell on credit): **6,083 establishments**.
  - **Total Non-Distress Observations:** $631 + 1,747 + 6,083 = \mathbf{8,461}$ establishments (NOT 8,463; the 2 `IND17 == -9` cases must be excluded).
  - **Excluded Missing Observations:** 29 cases (`IND14 == -9`) + 2 cases (`IND17 == -9`) = **31 establishments**.
  - **Total Valid Unconditional Sample:** $884 + 8,461 = \mathbf{9,345}$ establishments ($9,345 + 31 = 9,376$).
- **Sample Distinctions:**
  1. **Conditional Sample ($N = 1,515$):** Restricted to firms that sell on credit and faced customer delays. Evaluates the probability that delays precipitate liquidity failure (58.35% distress rate).
  2. **Unconditional Composite ($N = 9,345$):** Evaluates economy-wide prevalence of delay-induced liquidity problems (9.46% distress rate).

---

## 6. Complex Survey Design: The 898 Singleton Strata Verification

### 6.1 Diagnostic Proof of Singletons
In `India-2022-full-data.dta`, the variable `strata` partitions the 9,376 establishments into **2,443 strata**.
- Singletons ($n_h = 1$): **898 strata** (36.76% of all strata).
- Pairs ($n_h = 2$): **373 strata** (15.27% of all strata).
- Strata with $n_h \ge 3$: **1,172 strata** (47.97% of all strata).
- Max establishments in a stratum: **110 establishments**.

### 6.2 Structural Origin of Singletons
Cross-tabulation confirms that `strata` was generated as the exact Cartesian product of four administrative variables:
$$	ext{strata} = f(	ext{stratificationregioncode [24]}, 	ext{stratificationsectorcode [17]}, 	ext{stratificationsizecode [8]}, 	ext{stratificationpanelcode [2]})$$
Because 8 size codes and 2 panel statuses were crossed with 24 regions and 17 sectors, the theoretical cell count is $24 	imes 17 	imes 8 	imes 2 = 6,528$ potential cells. In the realized survey, 2,443 cells were populated, and 898 cells received exactly one completed interview.

### 6.3 Survey Declarations and Methodological Status
- **`idstd` is NOT a Primary Sampling Unit (Cluster):** Declaring `idstd` as a PSU treats each firm as an independent cluster. WBES is an unclustered single-stage stratified sample.
- **Tentative Status:** Survey declarations should be presented as **tentative** until official field listing documentation is reviewed.
- **Tentative Stata Declaration:**
  ```stata
  svyset [pw=wmedian], strata(strata) singleunit(scaled)
  ```
  *(The `singleunit(scaled)` option is necessary to prevent Stata from aborting due to the 898 singleton strata).*
- **Recommended Econometric Alternative:** Estimate weighted regressions (`[pw=wmedian]`) and cluster standard errors at the geographic region level (`a2`) or industry sector level (`a4a`):
  ```stata
  reg y x [pw=wmedian], vce(cluster a2)
  ```

---

## 7. Quality Checklist for Methodology Design

- [x] All negative codes (`-9`, `-8`, `-7`, `-6`) are converted to `NaN` / system missing.
- [x] Establishments with $n3 = -7$ and $l2 = -7$ (founded $<3$ years ago) are excluded from 3-year growth equations.
- [x] Performance growth is operationalized using the bounded Davis-Haltiwanger-Schuh (DHS) formula; OLS normality assumptions are correctly stated.
- [x] Credit denial models mark Heckman selection as exploratory due to rare-event bias ($N=55$) and exclusion restriction hurdles.
- [x] Outstanding debt models establish the Two-Part Model as the preferred baseline, avoiding automatic Tobit restrictions.
- [x] Missing borrower debt balances (109 cases) are strictly preserved as missing, never converted to zero.
- [x] Unconditional composite for `IND17` correctly tallies 8,461 non-distress cases ($N = 9,345$; 31 excluded as missing).
- [x] Trade credit terminology strictly refers to customer payment delays and associated liquidity problems, not customer defaults.
- [x] Survey design separates verified facts from tentative clustering assumptions.
