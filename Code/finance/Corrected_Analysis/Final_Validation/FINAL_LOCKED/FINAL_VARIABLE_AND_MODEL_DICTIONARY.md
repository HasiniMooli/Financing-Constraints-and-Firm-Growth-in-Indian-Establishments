# Final Variable and Econometric Model Dictionary
## Financing Risk and Financial Constraints among Entrepreneurial Firms
**World Bank Enterprise Survey (WBES) — India 2022 Microdata**

---

### Executive Overview & Purpose

This dictionary provides an exhaustive, authoritative reference for all variables, sample restrictions, derivation logic, missing value treatments, reference categories, and econometric specifications utilized in the final locked empirical analysis of the research paper:

> **"Financing Risk and Financial Constraints among Entrepreneurial Firms"**

All definitions and derivations correspond strictly to the raw microdata file `India-2022-full-data.dta` ($N = 9,376$ establishments, $K = 331$ raw variables), collected under the World Bank Enterprise Survey (WBES) India 2022 implementation.

---

### 1. Survey Sampling Architecture & Weighting Structure

#### 1.1 Sampling Frame & Coverage
The universe of the WBES India 2022 survey consists of formal (registered) private-sector non-agricultural commercial establishments with five or more employees across 24 sampling regions (21 individual states, 2 Union Territories, and 1 aggregated five-state North Eastern region) and three broad sectoral groups (Manufacturing, Retail Services, and Other Services).

#### 1.2 Stratification & Cluster Identifiers
*   **Stratification Identifier (`stratification`):**
    *   *Raw Variable:* `stratification` (Numerical identifier).
    *   *Description:* Unique stratum indicator combining Region (24 geographic areas), Industry Sector (Manufacturing, Retail, Services), and Firm Size (Small: 5–19, Medium: 20–99, Large: 100+).
    *   *Properties in Estimation Sample:* 135 active strata observed in the primary estimation sample ($N = 8,749$).
*   **Primary Sampling Unit (PSU) Identifier (`idstd`):**
    *   *Raw Variable:* `idstd` (Unique establishment identifier).
    *   *Description:* Distinct establishment ID code assigned by the World Bank. In the WBES enterprise design, each establishment represents a distinct primary sampling unit drawn from business registries.
    *   *Properties:* 9,376 unique values (zero duplicates).

#### 1.3 Sampling Weights & Population Benchmarks
The survey provides three distinct establishment-level sampling weights, designed to correct for variable sampling probabilities and non-response:
1.  **`wweak` (Primary Post-Stratification Weight):**
    *   *Description:* Recommended by the World Bank for general representative estimation. Post-stratified to the formal establishment universe.
    *   *Population Benchmark:* $\sum_{i=1}^{9376} wweak_i = 2,072,646$ establishments.
    *   *Usage:* Employed as the primary weighting variable across all main regression models (Models 2 and 3).
2.  **`wmedian` (Median Sampling Weight):**
    *   *Description:* Computed using median response rates within strata; used for sensitivity analysis.
    *   *Population Benchmark:* $\sum_{i=1}^{9376} wmedian_i = 1,928,953.62$ establishments.
    *   *Usage:* Employed in sampling weight sensitivity analysis (Table 7).
3.  **`wstrict` (Strict Eligibility Sampling Weight):**
    *   *Description:* Computed under strict assumptions regarding eligibility of non-responding units.
    *   *Population Benchmark:* $\sum_{i=1}^{9376} wstrict_i = 1,265,491$ establishments.
    *   *Usage:* Employed in sampling weight sensitivity analysis (Table 7).
4.  *Note on `wstrong`:* Variable `wstrong` does not exist in the official WBES India 2022 dataset. Earlier references to `wstrong` in legacy drafts represented clerical carryovers from other WBES country files and have been formally excised.

---

### 2. Missing-Value Conventions & Cleaning Rules

In accordance with standard World Bank Enterprise Survey coding protocol, negative integer values denote non-standard responses and must never be treated as valid numeric magnitudes:
*   `-9` = **Don't Know** (Respondent lacks information or cannot estimate).
*   `-8` = **Refusal** (Respondent declines to disclose confidential or sensitive financial data).
*   `-7` = **Not Applicable** (Question skipped due to routing logic/skip patterns).
*   `-6` / `-5` / `-4` / `-3` = Special conditional skip codes.
*   `.` (Stata system missing) / `NaN` (Python null) = Unadministered or unobserved.

**Recoding Rule:** Prior to all statistical calculations, all negative integer values across all variables are converted to null/missing (`np.nan`). Valid estimation samples are determined via strict pairwise or listwise complete-case analysis depending on the model specification.

---

### 3. Dependent Variables (Growth Outcomes)

#### 3.1 Davis-Haltiwanger-Schuh (DHS) Employment Growth (`dhs_emp`)
*   **Formula:**
    $$\text{dhs\_emp}_i = \frac{2 \times (l1_i - l2_i)}{l1_i + l2_i}$$
*   **Underlying Raw Variables:**
    *   `l1`: Permanent, full-time employees at the end of the last fiscal year ($t$).
    *   `l2`: Permanent, full-time employees three fiscal years ago ($t-3$).
*   **Mathematical Properties:**
    *   Bounded strictly in the symmetric interval $[-2.0, +2.0]$.
    *   A value of $+2.0$ represents entry/start-up expansion from zero; a value of $-2.0$ represents exit/complete shutdown.
    *   Accommodates substantial growth and contraction without being distorted by extreme outliers, unlike conventional logarithmic differences $\ln(l1) - \ln(l2)$, which are undefined when $l2 = 0$ or asymmetric for large changes.
*   **Sample Restriction:**
    *   Establishments must report valid non-negative values for both $l1$ and $l2$.
    *   In the primary employment model, $l2 > 0$ is required ($N = 8,749$). Establishments reporting $l2 = 0$ ($N = 4$) entered the formal employment status within the three-year window; their inclusion is examined in size sensitivity specifications (Table 6, $N = 8,753$).

#### 3.2 Davis-Haltiwanger-Schuh (DHS) Real Sales Growth (`dhs_sales`)
*   **Formula:**
    $$\text{dhs\_sales}_i = \frac{2 \times (\text{sales\_real}_{i,t} - \text{sales\_real}_{i,t-3})}{\text{sales\_real}_{i,t} + \text{sales\_real}_{i,t-3}}$$
*   **Underlying Raw Variables:**
    *   `d2`: Total annual sales in Indian Rupees (INR) for the last fiscal year ($t$).
    *   `n3`: Total annual sales in Indian Rupees (INR) three fiscal years ago ($t-3$).
    *   `a20y`: Last completed fiscal year reported by the establishment (2020–21 or 2021–22).
*   **Price Deflation Methodology:**
    *   Establishments reporting in Fiscal Year 2021–22 are deflated using base year FY 2018–19.
    *   Establishments reporting in Fiscal Year 2020–21 are deflated using base year FY 2017–18.
    *   Manufacturing establishments are deflated by the Reserve Bank of India (RBI) Wholesale Price Index (WPI) for Manufactured Products.
    *   Services establishments are deflated by the Consumer Price Index (CPI) for Services.
*   **Sample Restriction:**
    *   Both `d2` and `n3` must be strictly positive ($d2 > 0$ and $n3 > 0$).
    *   To ensure rigorous comparability with the employment equations, the primary sales model is estimated on the common comparison sample ($N = 8,742$), with sensitivity reported on the full sales sample ($N = 8,743$).

---

### 4. Primary Explanatory Variable: Subjective Financial Obstacle

#### 4.1 Access to Finance Obstacle (`k30`)
*   **Raw Variable:** `k30` ("How much of an obstacle is access to finance to the current operations of this establishment?").
*   **Question Type:** 5-point Likert scale subjective evaluation.
*   **Distribution in Estimation Sample ($N = 8,749$):**
    *   `k30 == 0`: **No Obstacle** ($N = 4,030$, 46.06%) $\rightarrow$ **Omitted Reference Category**.
    *   `k30 == 1`: **Minor Obstacle** ($N = 2,003$, 22.89%) $\rightarrow$ Dummy indicator `k30_minor`.
    *   `k30 == 2`: **Moderate Obstacle** ($N = 1,623$, 18.55%) $\rightarrow$ Dummy indicator `k30_moderate`.
    *   `k30 == 3`: **Major Obstacle** ($N = 824$, 9.42%) $\rightarrow$ Dummy indicator `k30_major`.
    *   `k30 == 4`: **Very Severe Obstacle** ($N = 269$, 3.07%) $\rightarrow$ Dummy indicator `k30_verysevere`.
*   **Cross-Tabulation by Survey Interview Cohort (`a20y`):**
    *   *FY 2020–21 Cohort ($N = 2,678$):*
        *   `k30 == 0`: 1,227
        *   `k30 == 1`: 593
        *   `k30 == 2`: 522
        *   `k30 == 3`: 285
        *   `k30 == 4`: **51**
    *   *FY 2021–22 Cohort ($N = 6,071$):*
        *   `k30 == 0`: 2,803
        *   `k30 == 1`: 1,410
        *   `k30 == 2`: 1,101
        *   `k30 == 3`: 539
        *   `k30 == 4`: **218**
    *   *Exact Sum for `k30 == 4`:* $51 + 218 = 269$. (The legacy report figure of 409 was an erroneous clerical artifact from an unstratified draft and is completely refuted by raw microdata).

---

### 5. Control Variables & Covariates

#### 5.1 Baseline Firm Size (`ln_l2`)
*   **Definition:** Natural logarithm of baseline permanent full-time employment: $\ln(l2)$.
*   **Purpose:** Controls for mean-reversion, Gibrat's Law deviations, and scale-dependent growth trajectories.
*   **Alternative Operationalizations Evaluated (Table 6):**
    1.  *Specification 1 (Baseline):* Continuous $\ln(l2)$, excluding $l2 = 0$ ($N = 8,749$).
    2.  *Specification 2:* Continuous $\ln(l2 + 1)$, retaining $l2 = 0$ establishments ($N = 8,753$).
    3.  *Specification 3:* Sampling Stratum Categorical Size (`a6a`):
        *   Small (5–19 employees): Omitted Reference Category ($N = 5,618$).
        *   Medium (20–99 employees): Dummy indicator ($N = 2,563$).
        *   Large (100+ employees): Dummy indicator ($N = 572$).
    4.  *Specification 4:* Endline Firm Size $\ln(l1)$ ($N = 8,753$).

#### 5.2 Firm Age (`ln_age`)
*   **Definition:** Natural logarithm of establishment operating age plus one: $\ln(\text{age}_i + 1)$, where $\text{age}_i = a20y_i - b5_i$.
*   **Raw Variable:** `b5` ("In what year did this establishment begin operations?").
*   **Missing Values:** 3 establishments in the raw data reported $-9$ (Don't Know) and are excluded from age models.

#### 5.3 Female Top Management (`female_manager`)
*   **Definition:** Binary indicator equal to 1 if the establishment's top manager is female; 0 otherwise.
*   **Raw Variable:** `b7a` ("Is the Top Manager female?").
*   **Coding:** $1 = \text{Yes}$ (Recoded to 1), $2 = \text{No}$ (Recoded to 0). Negative values recoded to `NaN`.

#### 5.4 Foreign Ownership Share (`foreign_owned`)
*   **Definition:** Binary indicator equal to 1 if private foreign individuals, companies, or organizations own 10% or more of the establishment; 0 otherwise.
*   **Raw Variable:** `b2b` ("Percentage of firm owned by private foreign individuals, companies or organizations").
*   **Threshold:** Consistent with standard IMF/OECD direct foreign investment definitions, $\ge 10\%$ is coded as 1, $< 10\%$ as 0.

#### 5.5 Legal Form of Organization (`legal_form`)
*   **Raw Variable:** `b1` ("What is the current legal status of the firm?").
*   **Categories:**
    *   Shareholding company with shares traded in the stock market (Public listed).
    *   Shareholding company with non-traded shares or privately held (Private limited).
    *   Sole proprietorship $\rightarrow$ **Omitted Reference Category**.
    *   Partnership.
    *   Limited partnership.
    *   Other legal forms.
*   **Dummies:** 4 binary indicators entered with Sole Proprietorship as reference.

#### 5.6 Exporter Status (`exporter`)
*   **Definition:** Binary indicator equal to 1 if direct exports account for 10% or more of total annual sales; 0 otherwise.
*   **Raw Variable:** `d3c` ("Percentage of total annual sales exported directly").

#### 5.7 Managerial Experience (`manager_exp`)
*   **Definition:** Number of years of experience the top manager has working in the establishment's industrial sector.
*   **Raw Variable:** `b7` ("How many years of experience working in this sector does the Top Manager have?").

#### 5.8 Financial Transparency & External Audit (`audited_statements`)
*   **Definition:** Binary indicator equal to 1 if the establishment had its annual financial statements audited by an external auditor; 0 otherwise.
*   **Raw Variable:** `k21` ("In the last fiscal year, were the establishment's financial statements reviewed and certified by an external auditor?").
*   **Coding:** $1 = \text{Yes}$ (Recoded to 1), $2 = \text{No}$ (Recoded to 0).
*   **Methodological Clarification:** This variable captures corporate governance, information asymmetry, and accounting transparency. It is NOT a measure of collateral availability.

---

### 6. Fixed Effects & Geographic Controls

#### 6.1 Industry Fixed Effects (`isic2`)
*   **Raw Variable:** `d1a2_v4` ("Detailed ISIC Rev. 4 code representing the activity that generated the largest proportion of annual sales").
*   **Derivation:**
    $$\text{isic2} = \lfloor \text{d1a2\_v4} / 100 \rfloor$$
*   **Microdata Properties:**
    *   Valid observations in raw data: Exactly 9,376 (0 missing, 0 negative values).
    *   Unique 4-digit codes observed: Exactly **218** (the legacy report figure of 233 was a clerical typo).
    *   Unique 2-digit divisions observed: Exactly **42**.
    *   Sum of observations across all 42 divisions: Exactly **9,376**.
*   **Econometric Implementation:**
    *   **41 dummy variables** are entered into the regression equations.
    *   **Omitted Reference Category:** Division 10 (**Manufacture of food products**, $N = 521$).
*   **Sectoral Distribution of 42 Divisions:**
    *   *Manufacturing (Divisions 10–33):* 24 divisions.
    *   *Construction & Utilities (Divisions 35, 41, 43):* 3 divisions.
    *   *Wholesale & Retail (Divisions 45, 46, 47):* 3 divisions.
    *   *Transportation, Storage & ICT (Divisions 49, 52, 53, 58, 61, 62, 63):* 7 divisions.
    *   *Commercial & Hospitality Services (Divisions 55, 56, 68, 71, 74):* 5 divisions.

#### 6.2 Regional Fixed Effects (`region`)
*   **Raw Variable:** `a2` ("Sampling Region / State").
*   **Microdata Properties:**
    *   Valid observations in raw data: Exactly 9,376 (0 missing, 0 negative values).
    *   Unique geographic categories: Exactly **24** (21 individual major states, 2 Union Territories, and 1 combined North Eastern state cluster).
*   **Econometric Implementation:**
    *   **23 dummy variables** are entered into the regression equations.
    *   **Omitted Reference Category:** Region 1 (**Andhra Pradesh**, $N = 574$).

---

### 7. Survey Temporal Structure & Interview Recall Indicator

#### 7.1 Last Completed Fiscal Year (`a20y`)
*   **Raw Variable:** `a20y` ("Last complete fiscal year").
*   **Observed Distribution in Raw Data ($N = 9,376$):**
    *   $\text{FY 2021–22}$ ($a20y = 2022$): 6,449 establishments (68.78%).
    *   $\text{FY 2020–21}$ ($a20y = 2021$): 2,927 establishments (31.22%).
*   **Fiscal Year End Month (`a20m`):**
    *   100.0% of establishments report Month 3 (March), conforming strictly to the Indian Standard Financial Year (April 1 to March 31).

#### 7.2 Fiscal Year Recall Indicator (`fy2022`)
*   **Definition:** Binary indicator equal to 1 if the establishment completed its survey interview referencing FY 2021–22; 0 if referencing FY 2020–21.
*   **Interaction Variables (Table 9):**
    *   `k30_minor_x_fy2022` = $k30\_minor \times fy2022$
    *   `k30_moderate_x_fy2022` = $k30\_moderate \times fy2022$
    *   `k30_major_x_fy2022` = $k30\_major \times fy2022$
    *   `k30_verysevere_x_fy2022` = $k30\_verysevere \times fy2022$

---

### 8. Econometric Estimation & Statistical Inference Framework

#### 8.1 Benchmark Regression Specification
For establishment $i$ belonging to industry division $j$ and region $r$:
$$g_i = \alpha + \sum_{k=1}^4 \beta_k \, \mathbf{1}(k30_i = k) + \mathbf{X}_i' \boldsymbol{\gamma} + \delta_j + \lambda_r + \varepsilon_i$$
where:
*   $g_i$ is DHS employment growth (`dhs_emp`) or DHS real sales growth (`dhs_sales`).
*   $\mathbf{1}(k30_i = k)$ are the four financial obstacle dummy indicators relative to the omitted baseline ($k30_i = 0$, No Obstacle).
*   $\mathbf{X}_i$ is the vector of firm-level covariates (baseline size, age, ownership, management, legal form, audit status).
*   $\delta_j$ represents 41 industry division fixed effects.
*   $\lambda_r$ represents 23 regional fixed effects.

#### 8.2 Standard Error Estimators
To maintain complete methodological transparency, every principal regression model is evaluated under three distinct statistical inference paradigms:
1.  **Model 1 (OLS / HC1):**
    Unweighted Ordinary Least Squares with White (1980) heteroskedasticity-consistent covariance matrix:
    $$\widehat{\mathbf{V}}_{\text{HC1}} = (\mathbf{X}'\mathbf{X})^{-1} \left( \frac{n}{n-k} \sum_{i=1}^n \hat{e}_i^2 \mathbf{x}_i \mathbf{x}_i' \right) (\mathbf{X}'\mathbf{X})^{-1}$$
2.  **Model 2 (WLS / HC1):**
    Weighted Least Squares utilizing primary post-stratification weight `wweak` with MacKinnon-White robust standard errors:
    $$\widehat{\mathbf{V}}_{\text{WLS-HC1}} = (\mathbf{X}'\mathbf{W}\mathbf{X})^{-1} \left( \frac{n}{n-k} \sum_{i=1}^n w_i^2 \hat{e}_i^2 \mathbf{x}_i \mathbf{x}_i' \right) (\mathbf{X}'\mathbf{W}\mathbf{X})^{-1}$$
3.  **Model 3 (Full Complex Survey Design / Taylor Series Linearization):**
    Weighted Least Squares incorporating stratified multistage survey design (`stratification` strata and `idstd` clustering), identical to Stata's `svy: regress`. Standard errors are computed via first-order Taylor series expansion:
    $$\widehat{\mathbf{V}}_{\text{svy}} = (\mathbf{X}'\mathbf{W}\mathbf{X})^{-1} \mathbf{G} (\mathbf{X}'\mathbf{W}\mathbf{X})^{-1}$$
    where $\mathbf{G} = \sum_{h=1}^H \frac{n_h}{n_h - 1} \sum_{c=1}^{n_h} (\mathbf{z}_{hc} - \bar{\mathbf{z}}_h)(\mathbf{z}_{hc} - \bar{\mathbf{z}}_h)'$, with $\mathbf{z}_{hc} = \sum_{i \in c} w_{hci} \hat{e}_{hci} \mathbf{x}_{hci}$. Degrees of freedom equal $n_{\text{clusters}} - n_{\text{strata}} = 8,749 - 135 = 8,614$ (for baseline model) or equivalent subpopulation design degrees of freedom.

---

### 9. Hypothesis Testing & Formal Diagnostics

1.  **Joint Significance Test of Obstacle Indicators:**
    $$H_0: \beta_1 = \beta_2 = \beta_3 = \beta_4 = 0$$
    Evaluated using multi-parameter Wald test distributed as $\chi^2(4)$ under HC1 and $F(4, \text{df}_{\text{svy}})$ under complex survey design.
2.  **Ordered Monotonic Trend Test:**
    Linear trend specification replacing the 4 dummy indicators with the single ordered scalar $k30_i \in \{0, 1, 2, 3, 4\}$:
    $$H_0: \beta_{\text{trend}} = 0$$
3.  **Adjacent Category Contrast Tests:**
    Pairwise tests evaluating whether severity escalations produce statistically discernible marginal growth penalties:
    *   Minor vs. No Obstacle: $H_0: \beta_1 = 0$
    *   Moderate vs. Minor: $H_0: \beta_2 - \beta_1 = 0$
    *   Major vs. Moderate: $H_0: \beta_3 - \beta_2 = 0$
    *   Very Severe vs. Major: $H_0: \beta_4 - \beta_3 = 0$
4.  **Extreme Category Contrast Test:**
    $$H_0: \beta_4 = 0 \quad (\text{Very Severe vs. No Obstacle})$$
5.  **Cohort Stability & Structural Heterogeneity Test:**
    Pooled interaction model testing whether financial obstacle penalties differ between interview fiscal cohorts:
    $$H_0: \beta_{1 \times \text{fy2022}} = \beta_{2 \times \text{fy2022}} = \beta_{3 \times \text{fy2022}} = \beta_{4 \times \text{fy2022}} = 0$$
    Evaluated via joint Wald $F$-test under complex survey design.

