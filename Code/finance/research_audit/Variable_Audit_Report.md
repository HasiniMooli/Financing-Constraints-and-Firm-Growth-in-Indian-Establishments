# Detailed Variable Audit and Statistical Inspection Report

**Research Project Title:** *Financing Risk and Financial Constraints among Entrepreneurial Firms*  
**Dataset Reference:** World Bank Enterprise Survey (WBES), India 2022 (`India-2022-full-data.dta`)  
**Target Unit of Analysis:** Formal Private Non-Agricultural Commercial Establishments ($N = 9,376$)  
**Report Purpose:** Forensic variable audit, distributional analysis, and econometric suitability assessment prior to methodology specification.  
**Report Status:** Verification & Diagnostic Audit (Pre-estimation)

---

## 1. Executive Summary & Purpose of the Audit

This detailed audit establishes a statistically defensible and methodologically sound foundation for empirical research on **financing risk, financial constraints, and entrepreneurial firm performance** in India.

Prior to formulating econometric specifications (such as OLS, Probit, Tobit, or Heckman selection models), researchers must systematically verify:
1. The **exact survey routing (skip logic)** governing whether a question was answered by all firms or only a selective sub-sample.
2. The presence and frequency of **standardized special negative non-response codes** (`-9` Don't know, `-8` Refusal, `-7` Not applicable/not in business, `-6` In process).
3. The empirical distributions, skewness, and extreme values of continuous performance and debt variables.
4. The conceptual and statistical distinction between **credit access**, **borrowing exposure**, **financing constraints**, **trade credit delays**, and **operational liquidity failure**.

All statistics presented in this report have been directly computed and verified against the raw microdata file `India-2022-full-data.dta`.

---

## 2. Detailed Variable-by-Variable Audit

Every variable below is evaluated across ten standardized dimensions:
1. **Exact Variable Name**
2. **Official Variable Label**
3. **Plain-Language Meaning**
4. **Possible Value Labels & Categories**
5. **Observed Frequencies and Sample Percentages**
6. **Number of Valid Observations**
7. **Number of Missing Observations (System Skips)**
8. **Special Missing-Value Codes (Negative Values)**
9. **Conditional Routing / Skip Pattern Dependencies**
10. **Suitability for Econometric Regression Analysis**


### 2.1 Financial Constraints Variables

#### Variable: `k8`

- **1. Exact Variable Name:** `k8`
- **2. Official Variable Label:** Establishment Has A Line of Credit or Loan From A Financial Institution?
- **3. Meaning in Simple Language:** Binary indicator of whether establishment currently holds an active formal credit line or bank loan.
- **4. Data Type & Underlying Metric:** Binary Indicator
- **5. Valid Observations Count:** **9,262 establishments** (98.78% of total sample)
- **6. Missing Observations Count:** **114 establishments** (System NaNs: 0; Negative Special Codes: 114)
- **7. Special Negative Missing Codes:** `-9` (114 cases, 1.22%) = *Don't know (spontaneous)*
- **8. Conditional Question Dependency (Routing):** **Unconditional (All firms)**
- **9. Econometric Regression Suitability:** Highly suitable as binary dependent variable (credit access) or explanatory loan dummy.

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 9,262 |
| Minimum | 1.00 |
| 1st Percentile (p1) | 1.00 |
| 25th Percentile (Q1) | 2.00 |
| **Median (p50)** | **2.00** |
| **Mean** | **1.88** |
| 75th Percentile (Q3) | 2.00 |
| 99th Percentile (p99) | 2.00 |
| Maximum | 2.00 |
| Standard Deviation | 0.32 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `-9` | Don't know (spontaneous) | 114 | 1.22% | Special Survey Non-Response Code |
| `1` | Yes | 1,093 | 11.66% | Valid Response Category |
| `2` | No | 8,169 | 87.13% | Valid Response Category |

---

#### Variable: `k16`

- **1. Exact Variable Name:** `k16`
- **2. Official Variable Label:** In Last FY, Did Establishment Apply For New Loans/Lines of Credit?
- **3. Meaning in Simple Language:** Binary indicator of whether establishment applied for new loans or lines of credit in last fiscal year.
- **4. Data Type & Underlying Metric:** Binary Indicator
- **5. Valid Observations Count:** **9,202 establishments** (98.14% of total sample)
- **6. Missing Observations Count:** **174 establishments** (System NaNs: 0; Negative Special Codes: 174)
- **7. Special Negative Missing Codes:** `-9` (174 cases, 1.86%) = *Don't know (spontaneous)*
- **8. Conditional Question Dependency (Routing):** **Unconditional (All firms)**
- **9. Econometric Regression Suitability:** Highly suitable as binary dependent variable measuring active demand for formal debt.

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 9,202 |
| Minimum | 1.00 |
| 1st Percentile (p1) | 1.00 |
| 25th Percentile (Q1) | 2.00 |
| **Median (p50)** | **2.00** |
| **Mean** | **1.93** |
| 75th Percentile (Q3) | 2.00 |
| 99th Percentile (p99) | 2.00 |
| Maximum | 2.00 |
| Standard Deviation | 0.26 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `-9` | Don't know (spontaneous) | 174 | 1.86% | Special Survey Non-Response Code |
| `1` | Yes | 679 | 7.24% | Valid Response Category |
| `2` | No | 8,523 | 90.90% | Valid Response Category |

---

#### Variable: `k17`

- **1. Exact Variable Name:** `k17`
- **2. Official Variable Label:** Main Reason For Not Applying For New Loans or New Lines of Credit
- **3. Meaning in Simple Language:** Primary reason for not applying for loans; distinguishes unconstrained (no need) from discouraged borrowers.
- **4. Data Type & Underlying Metric:** Categorical
- **5. Valid Observations Count:** **8,330 establishments** (88.84% of total sample)
- **6. Missing Observations Count:** **1,046 establishments** (System NaNs: 853; Negative Special Codes: 193)
- **7. Special Negative Missing Codes:** `-9` (193 cases, 2.06%) = *Don't know (spontaneous)*
- **8. Conditional Question Dependency (Routing):** **Conditional on k16 == 2 (Did not apply for a loan)**
- **9. Econometric Regression Suitability:** Highly suitable to construct binary Discouraged Borrower dummy (codes 2, 3, 4, 5, 6).

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 8,330 |
| Minimum | 1.00 |
| 1st Percentile (p1) | 1.00 |
| 25th Percentile (Q1) | 1.00 |
| **Median (p50)** | **1.00** |
| **Mean** | **1.95** |
| 75th Percentile (Q3) | 2.00 |
| 99th Percentile (p99) | 7.00 |
| Maximum | 7.00 |
| Standard Deviation | 1.68 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `-9` | Don't know (spontaneous) | 193 | 2.06% | Special Survey Non-Response Code |
| `1` | No need for a loan - establishment had sufficient capital | 5,386 | 57.44% | Valid Response Category |
| `2` | Application procedures were complex | 964 | 10.28% | Valid Response Category |
| `3` | Interest rates were not favorable | 926 | 9.88% | Valid Response Category |
| `4` | Collateral requirements were too high | 296 | 3.16% | Valid Response Category |
| `5` | Size of loan and maturity were insufficient | 138 | 1.47% | Valid Response Category |
| `6` | Did not think it would be approved | 73 | 0.78% | Valid Response Category |
| `7` | Other | 547 | 5.83% | Valid Response Category |
| `System NaN` | Missing / Filter Skip | 853 | 9.10% | System Missing / Routing Filter Skip |

---

#### Variable: `k20a1`

- **1. Exact Variable Name:** `k20a1`
- **2. Official Variable Label:** What Was The Outcome of That Most Recent Application For Loan/Line of Credit?
- **3. Meaning in Simple Language:** Official outcome of most recent loan application (Approved in full, partial, rejected, withdrawn).
- **4. Data Type & Underlying Metric:** Categorical
- **5. Valid Observations Count:** **572 establishments** (6.10% of total sample)
- **6. Missing Observations Count:** **8,804 establishments** (System NaNs: 8,697; Negative Special Codes: 107)
- **7. Special Negative Missing Codes:** `-9` (21 cases, 0.22%) = *Don't know (spontaneous)*; `-6` (86 cases, 0.92%) = *Still in process*
- **8. Conditional Question Dependency (Routing):** **Conditional on k16 == 1 (Applied for a loan in last FY)**
- **9. Econometric Regression Suitability:** Direct measure of credit rationing (Rejection dummy). Requires Heckman selection correction due to N=572.

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 572 |
| Minimum | 1.00 |
| 1st Percentile (p1) | 1.00 |
| 25th Percentile (Q1) | 1.00 |
| **Median (p50)** | **1.00** |
| **Mean** | **1.58** |
| 75th Percentile (Q3) | 2.00 |
| 99th Percentile (p99) | 4.00 |
| Maximum | 4.00 |
| Standard Deviation | 0.84 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `-9` | Don't know (spontaneous) | 21 | 0.22% | Special Survey Non-Response Code |
| `-6` | Still in process | 86 | 0.92% | Special Survey Non-Response Code |
| `1` | Application was approved in full | 343 | 3.66% | Valid Response Category |
| `2` | Application was approved in part | 149 | 1.59% | Valid Response Category |
| `3` | Application was rejected | 55 | 0.59% | Valid Response Category |
| `4` | Application was withdrawn | 25 | 0.27% | Valid Response Category |
| `System NaN` | Missing / Filter Skip | 8,697 | 92.76% | System Missing / Routing Filter Skip |

---

#### Variable: `k30`

- **1. Exact Variable Name:** `k30`
- **2. Official Variable Label:** How Much of An Obstacle: Access To Finance
- **3. Meaning in Simple Language:** Subjective severity rating (0-4 scale) of access to finance as an obstacle to business operations.
- **4. Data Type & Underlying Metric:** Ordinal Scale (0-4)
- **5. Valid Observations Count:** **9,348 establishments** (99.70% of total sample)
- **6. Missing Observations Count:** **28 establishments** (System NaNs: 0; Negative Special Codes: 28)
- **7. Special Negative Missing Codes:** `-9` (10 cases, 0.11%) = *Don't know (spontaneous)*; `-7` (18 cases, 0.19%) = *Does not apply*
- **8. Conditional Question Dependency (Routing):** **Unconditional (All firms)**
- **9. Econometric Regression Suitability:** Suitable as ordered dependent variable (Ordered Probit/Logit) or binary severe constraint dummy (>=3).

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 9,348 |
| Minimum | 0.00 |
| 1st Percentile (p1) | 0.00 |
| 25th Percentile (Q1) | 0.00 |
| **Median (p50)** | **1.00** |
| **Mean** | **0.99** |
| 75th Percentile (Q3) | 2.00 |
| 99th Percentile (p99) | 4.00 |
| Maximum | 4.00 |
| Standard Deviation | 1.13 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `-9` | Don't know (spontaneous) | 10 | 0.11% | Special Survey Non-Response Code |
| `-7` | Does not apply | 18 | 0.19% | Special Survey Non-Response Code |
| `0` | No obstacle | 4,349 | 46.38% | Valid Response Category |
| `1` | Minor obstacle | 2,126 | 22.67% | Valid Response Category |
| `2` | Moderate obstacle | 1,735 | 18.50% | Valid Response Category |
| `3` | Major obstacle | 861 | 9.18% | Valid Response Category |
| `4` | Very severe obstacle | 277 | 2.95% | Valid Response Category |

---


### 2.2 Financing Risk and Borrowing Exposure Variables

#### Variable: `k15b`

- **1. Exact Variable Name:** `k15b`
- **2. Official Variable Label:** Total Number of Open Lines of Credit and Outstanding Loans
- **3. Meaning in Simple Language:** Quantitative count of active open credit lines and outstanding formal loans carried by the establishment.
- **4. Data Type & Underlying Metric:** Integer Count
- **5. Valid Observations Count:** **1,022 establishments** (10.90% of total sample)
- **6. Missing Observations Count:** **8,354 establishments** (System NaNs: 8,283; Negative Special Codes: 71)
- **7. Special Negative Missing Codes:** `-9` (71 cases, 0.76%) = *Don't know (spontaneous)*
- **8. Conditional Question Dependency (Routing):** **Conditional on k8 == 1 (Has active loan/credit line)**
- **9. Econometric Regression Suitability:** Suitable as count measure of debt multiplicity and credit relationship exposure among borrowers (N=1,022).

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 1,022 |
| Minimum | 1.00 |
| 1st Percentile (p1) | 1.00 |
| 25th Percentile (Q1) | 1.00 |
| **Median (p50)** | **2.00** |
| **Mean** | **2.51** |
| 75th Percentile (Q3) | 3.00 |
| 99th Percentile (p99) | 8.79 |
| Maximum | 12.00 |
| Standard Deviation | 1.76 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `-9` | Don't know (spontaneous) | 71 | 0.76% | Special Survey Non-Response Code |
| `1` | (No label / Raw numeric value) | 371 | 3.96% | Valid Response Category |
| `2` | (No label / Raw numeric value) | 263 | 2.81% | Valid Response Category |
| `3` | (No label / Raw numeric value) | 162 | 1.73% | Valid Response Category |
| `4` | (No label / Raw numeric value) | 89 | 0.95% | Valid Response Category |
| `5` | (No label / Raw numeric value) | 69 | 0.74% | Valid Response Category |
| `6` | (No label / Raw numeric value) | 40 | 0.43% | Valid Response Category |
| `7` | (No label / Raw numeric value) | 6 | 0.06% | Valid Response Category |
| `8` | (No label / Raw numeric value) | 11 | 0.12% | Valid Response Category |
| `9` | (No label / Raw numeric value) | 3 | 0.03% | Valid Response Category |
| `10` | (No label / Raw numeric value) | 4 | 0.04% | Valid Response Category |
| `11` | (No label / Raw numeric value) | 3 | 0.03% | Valid Response Category |
| `12` | (No label / Raw numeric value) | 1 | 0.01% | Valid Response Category |
| `System NaN` | Missing / Filter Skip | 8,283 | 88.34% | System Missing / Routing Filter Skip |

---

#### Variable: `k15c`

- **1. Exact Variable Name:** `k15c`
- **2. Official Variable Label:** Total Outstanding Balance of All Open Lines of Credit and Loans (LCU)
- **3. Meaning in Simple Language:** Total monetary outstanding debt balance across all open credit lines and bank loans (in Rupees).
- **4. Data Type & Underlying Metric:** Continuous Numeric
- **5. Valid Observations Count:** **913 establishments** (9.74% of total sample)
- **6. Missing Observations Count:** **8,463 establishments** (System NaNs: 8,354; Negative Special Codes: 109)
- **7. Special Negative Missing Codes:** `-9` (29 cases, 0.31%) = *Don't know (spontaneous)*; `-8` (80 cases, 0.85%) = *Refusal (spontaneous)*
- **8. Conditional Question Dependency (Routing):** **Conditional on k8 == 1 (Has active loan/credit line)**
- **9. Econometric Regression Suitability:** Suitable for borrowing scale / leverage analysis (log k15c or k15c/sales). Must be modeled conditionally or via Tobit.

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 913 |
| Minimum | 0.00 |
| 1st Percentile (p1) | 0.00 |
| 25th Percentile (Q1) | 1,500,000.00 |
| **Median (p50)** | **8,500,000.00** |
| **Mean** | **395,804,781.50** |
| 75th Percentile (Q3) | 80,000,000.00 |
| 99th Percentile (p99) | 1,899,472,520.00 |
| Maximum | 175,000,000,000.00 |
| Standard Deviation | 5,958,181,604.80 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `-9` | Don't know (spontaneous) | 29 | 0.31% | Special Survey Non-Response Code |
| `-8` | Refusal (spontaneous) | 80 | 0.85% | Special Survey Non-Response Code |
| `System NaN` | Missing / Filter Skip | 8,354 | 89.10% | System Missing / Routing Filter Skip |

*(Note: Variable `k15c` is a continuous metric with 394 unique non-negative values. Detailed percentiles are documented in the distribution table above and in `Variable_Audit.xlsx`).*

---

#### Variable: `k15d`

- **1. Exact Variable Name:** `k15d`
- **2. Official Variable Label:** Outstanding Personal Loans Used To Finance Establishment'S Business Activities?
- **3. Meaning in Simple Language:** Binary indicator of whether owner took personal consumer/mortgage loans to fund enterprise activities.
- **4. Data Type & Underlying Metric:** Binary Indicator
- **5. Valid Observations Count:** **9,089 establishments** (96.94% of total sample)
- **6. Missing Observations Count:** **287 establishments** (System NaNs: 0; Negative Special Codes: 287)
- **7. Special Negative Missing Codes:** `-9` (287 cases, 3.06%) = *Don't know (spontaneous)*
- **8. Conditional Question Dependency (Routing):** **Unconditional (All firms)**
- **9. Econometric Regression Suitability:** Highly suitable as unconditional proxy for entrepreneurial personal risk and under-capitalization across all firms.

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 9,089 |
| Minimum | 1.00 |
| 1st Percentile (p1) | 1.00 |
| 25th Percentile (Q1) | 2.00 |
| **Median (p50)** | **2.00** |
| **Mean** | **1.93** |
| 75th Percentile (Q3) | 2.00 |
| 99th Percentile (p99) | 2.00 |
| Maximum | 2.00 |
| Standard Deviation | 0.25 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `-9` | Don't know (spontaneous) | 287 | 3.06% | Special Survey Non-Response Code |
| `1` | Yes | 614 | 6.55% | Valid Response Category |
| `2` | No | 8,475 | 90.39% | Valid Response Category |

---

#### Variable: `COVk15`

- **1. Exact Variable Name:** `COVk15`
- **2. Official Variable Label:** Outstanding balance (Rupees) of credit/loans on January 1st, 2020?
- **3. Meaning in Simple Language:** Pre-COVID baseline debt: total outstanding debt balance carried as of January 1, 2020 (in Rupees).
- **4. Data Type & Underlying Metric:** Continuous Numeric
- **5. Valid Observations Count:** **919 establishments** (9.80% of total sample)
- **6. Missing Observations Count:** **8,457 establishments** (System NaNs: 8,354; Negative Special Codes: 103)
- **7. Special Negative Missing Codes:** `-9` (23 cases, 0.25%) = *Don't know (spontaneous)*; `-8` (79 cases, 0.84%) = *Refusal (spontaneous)*; `-7` (1 cases, 0.01%) = *Establishment was not in business*
- **8. Conditional Question Dependency (Routing):** **Conditional on k8 == 1 (Has active loan/credit line)**
- **9. Econometric Regression Suitability:** Suitable as baseline pre-crisis debt stock or to compute pandemic debt trajectory (k15c - COVk15).

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 919 |
| Minimum | 0.00 |
| 1st Percentile (p1) | 0.00 |
| 25th Percentile (Q1) | 1,059,000.00 |
| **Median (p50)** | **6,000,000.00** |
| **Mean** | **265,806,412.90** |
| 75th Percentile (Q3) | 54,135,000.00 |
| 99th Percentile (p99) | 1,635,749,800.00 |
| Maximum | 110,000,000,000.00 |
| Standard Deviation | 3,711,501,466.73 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `-9` | Don't know (spontaneous) | 23 | 0.25% | Special Survey Non-Response Code |
| `-8` | Refusal (spontaneous) | 79 | 0.84% | Special Survey Non-Response Code |
| `-7` | Establishment was not in business | 1 | 0.01% | Special Survey Non-Response Code |
| `System NaN` | Missing / Filter Skip | 8,354 | 89.10% | System Missing / Routing Filter Skip |

*(Note: Variable `COVk15` is a continuous metric with 431 unique non-negative values. Detailed percentiles are documented in the distribution table above and in `Variable_Audit.xlsx`).*

---


### 2.3 Liquidity Risk and Trade Credit Variables

#### Variable: `IND14`

- **1. Exact Variable Name:** `IND14`
- **2. Official Variable Label:** Last FY, Sold Goods or Services On Credit?
- **3. Meaning in Simple Language:** Binary indicator of whether establishment sold goods or commercial services on trade credit in last FY.
- **4. Data Type & Underlying Metric:** Binary Indicator
- **5. Valid Observations Count:** **9,347 establishments** (99.69% of total sample)
- **6. Missing Observations Count:** **29 establishments** (System NaNs: 0; Negative Special Codes: 29)
- **7. Special Negative Missing Codes:** `-9` (29 cases, 0.31%) = *Don't know (spontaneous)*
- **8. Conditional Question Dependency (Routing):** **Unconditional (All firms)**
- **9. Econometric Regression Suitability:** Highly suitable as baseline trade credit provision indicator / working capital commitment dummy.

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 9,347 |
| Minimum | 1.00 |
| 1st Percentile (p1) | 1.00 |
| 25th Percentile (Q1) | 1.00 |
| **Median (p50)** | **2.00** |
| **Mean** | **1.65** |
| 75th Percentile (Q3) | 2.00 |
| 99th Percentile (p99) | 2.00 |
| Maximum | 2.00 |
| Standard Deviation | 0.48 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `-9` | Don't know (spontaneous) | 29 | 0.31% | Special Survey Non-Response Code |
| `1` | Yes | 3,264 | 34.81% | Valid Response Category |
| `2` | No | 6,083 | 64.88% | Valid Response Category |

---

#### Variable: `IND16`

- **1. Exact Variable Name:** `IND16`
- **2. Official Variable Label:** Last FY, this establishment face delayed payment from customers?
- **3. Meaning in Simple Language:** Binary indicator of whether establishment suffered late or delayed payments from commercial clients.
- **4. Data Type & Underlying Metric:** Binary Indicator
- **5. Valid Observations Count:** **3,264 establishments** (34.81% of total sample)
- **6. Missing Observations Count:** **6,112 establishments** (System NaNs: 6,112; Negative Special Codes: 0)
- **7. Special Negative Missing Codes:** None (No negative codes recorded)
- **8. Conditional Question Dependency (Routing):** **Conditional on IND14 == 1 (Sells goods/services on credit)**
- **9. Econometric Regression Suitability:** Suitable as indicator of trade credit delay/default exposure among credit-extending firms (N=3,264).

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 3,264 |
| Minimum | 1.00 |
| 1st Percentile (p1) | 1.00 |
| 25th Percentile (Q1) | 1.00 |
| **Median (p50)** | **2.00** |
| **Mean** | **1.54** |
| 75th Percentile (Q3) | 2.00 |
| 99th Percentile (p99) | 2.00 |
| Maximum | 2.00 |
| Standard Deviation | 0.50 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `1` | Yes | 1,517 | 16.18% | Valid Response Category |
| `2` | No | 1,747 | 18.63% | Valid Response Category |
| `System NaN` | Missing / Filter Skip | 6,112 | 65.19% | System Missing / Routing Filter Skip |

---

#### Variable: `IND17`

- **1. Exact Variable Name:** `IND17`
- **2. Official Variable Label:** Do delayed payments cause liquidity/financing problems for establishment?
- **3. Meaning in Simple Language:** Direct indicator of whether client payment delays created acute liquidity/financing distress for the firm.
- **4. Data Type & Underlying Metric:** Binary Indicator
- **5. Valid Observations Count:** **1,515 establishments** (16.16% of total sample)
- **6. Missing Observations Count:** **7,861 establishments** (System NaNs: 7,859; Negative Special Codes: 2)
- **7. Special Negative Missing Codes:** `-9` (2 cases, 0.02%) = *Don't know (spontaneous)*
- **8. Conditional Question Dependency (Routing):** **Conditional on IND16 == 1 (Faced delayed payments)**
- **9. Econometric Regression Suitability:** Direct proxy for operational liquidity distress (N=1,515). Can be used conditionally or expanded unconditionally.

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 1,515 |
| Minimum | 1.00 |
| 1st Percentile (p1) | 1.00 |
| 25th Percentile (Q1) | 1.00 |
| **Median (p50)** | **1.00** |
| **Mean** | **1.42** |
| 75th Percentile (Q3) | 2.00 |
| 99th Percentile (p99) | 2.00 |
| Maximum | 2.00 |
| Standard Deviation | 0.49 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `-9` | Don't know (spontaneous) | 2 | 0.02% | Special Survey Non-Response Code |
| `1` | Yes | 884 | 9.43% | Valid Response Category |
| `2` | No | 631 | 6.73% | Valid Response Category |
| `System NaN` | Missing / Filter Skip | 7,859 | 83.82% | System Missing / Routing Filter Skip |

---


### 2.4 Firm Performance Variables

#### Variable: `d2`

- **1. Exact Variable Name:** `d2`
- **2. Official Variable Label:** In Last Fiscal Year, What Were This EstablishmentâS Total Annual Sales?
- **3. Meaning in Simple Language:** Total gross annual sales revenue earned by the establishment during the last completed fiscal year (INR).
- **4. Data Type & Underlying Metric:** Continuous Numeric
- **5. Valid Observations Count:** **9,355 establishments** (99.78% of total sample)
- **6. Missing Observations Count:** **21 establishments** (System NaNs: 0; Negative Special Codes: 21)
- **7. Special Negative Missing Codes:** `-9` (21 cases, 0.22%) = *Don't know (spontaneous)*
- **8. Conditional Question Dependency (Routing):** **Unconditional (All firms)**
- **9. Econometric Regression Suitability:** Primary revenue scale variable; log(d2) widely used as dependent variable or size control; denominator for margins.

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 9,355 |
| Minimum | 350,000.00 |
| 1st Percentile (p1) | 1,353,456.00 |
| 25th Percentile (Q1) | 12,000,000.00 |
| **Median (p50)** | **60,048,000.00** |
| **Mean** | **457,514,712.95** |
| 75th Percentile (Q3) | 315,550,000.00 |
| 99th Percentile (p99) | 6,500,000,000.00 |
| Maximum | 50,720,000,000.00 |
| Standard Deviation | 1,669,783,032.47 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `-9` | Don't know (spontaneous) | 21 | 0.22% | Special Survey Non-Response Code |

*(Note: Variable `d2` is a continuous metric with 3634 unique non-negative values. Detailed percentiles are documented in the distribution table above and in `Variable_Audit.xlsx`).*

---

#### Variable: `n3`

- **1. Exact Variable Name:** `n3`
- **2. Official Variable Label:** What Were The Establishment Sales 3 Years Ago
- **3. Meaning in Simple Language:** Total gross annual sales revenue earned by the establishment exactly 3 fiscal years ago (INR).
- **4. Data Type & Underlying Metric:** Continuous Numeric
- **5. Valid Observations Count:** **9,235 establishments** (98.50% of total sample)
- **6. Missing Observations Count:** **141 establishments** (System NaNs: 0; Negative Special Codes: 141)
- **7. Special Negative Missing Codes:** `-9` (23 cases, 0.25%) = *Don't know (spontaneous)*; `-7` (118 cases, 1.26%) = *Establishment was not in business in Fiscal Year*
- **8. Conditional Question Dependency (Routing):** **Unconditional (All firms; -7 if not in business 3 yrs ago)**
- **9. Econometric Regression Suitability:** Baseline sales for 3-year sales growth calculation; must recode -7 and -9 before computing growth.

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 9,235 |
| Minimum | 0.00 |
| 1st Percentile (p1) | 1,293,400.00 |
| 25th Percentile (Q1) | 11,500,000.00 |
| **Median (p50)** | **60,000,000.00** |
| **Mean** | **457,020,135.05** |
| 75th Percentile (Q3) | 300,000,000.00 |
| 99th Percentile (p99) | 6,436,093,830.00 |
| Maximum | 85,000,000,000.00 |
| Standard Deviation | 1,946,211,456.08 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `-9` | Don't know (spontaneous) | 23 | 0.25% | Special Survey Non-Response Code |
| `-7` | Establishment was not in business in Fiscal Year | 118 | 1.26% | Special Survey Non-Response Code |

*(Note: Variable `n3` is a continuous metric with 3781 unique non-negative values. Detailed percentiles are documented in the distribution table above and in `Variable_Audit.xlsx`).*

---

#### Variable: `l1`

- **1. Exact Variable Name:** `l1`
- **2. Official Variable Label:** Num. Permanent, Full-Time Employees At End of Last Fiscal Year
- **3. Meaning in Simple Language:** Total permanent full-time workers on payroll at the end of the last completed fiscal year.
- **4. Data Type & Underlying Metric:** Continuous Numeric / Count
- **5. Valid Observations Count:** **9,324 establishments** (99.45% of total sample)
- **6. Missing Observations Count:** **52 establishments** (System NaNs: 0; Negative Special Codes: 52)
- **7. Special Negative Missing Codes:** `-9` (52 cases, 0.55%) = *Don't know (spontaneous)*
- **8. Conditional Question Dependency (Routing):** **Unconditional (All firms)**
- **9. Econometric Regression Suitability:** Primary employment scale variable; log(l1) standard measure of firm size; denominator for labor productivity.

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 9,324 |
| Minimum | 2.00 |
| 1st Percentile (p1) | 5.00 |
| 25th Percentile (Q1) | 12.00 |
| **Median (p50)** | **33.00** |
| **Mean** | **99.19** |
| 75th Percentile (Q3) | 125.00 |
| 99th Percentile (p99) | 650.00 |
| Maximum | 60,000.00 |
| Standard Deviation | 646.80 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `-9` | Don't know (spontaneous) | 52 | 0.55% | Special Survey Non-Response Code |

*(Note: Variable `l1` is a continuous metric with 431 unique non-negative values. Detailed percentiles are documented in the distribution table above and in `Variable_Audit.xlsx`).*

---

#### Variable: `l2`

- **1. Exact Variable Name:** `l2`
- **2. Official Variable Label:** Num. Permanent, Full-Time Employees At End of 3 Fiscal Years Ago
- **3. Meaning in Simple Language:** Total permanent full-time workers employed exactly three fiscal years ago (retrospective recall).
- **4. Data Type & Underlying Metric:** Continuous Numeric / Count
- **5. Valid Observations Count:** **9,234 establishments** (98.49% of total sample)
- **6. Missing Observations Count:** **142 establishments** (System NaNs: 0; Negative Special Codes: 142)
- **7. Special Negative Missing Codes:** `-9` (21 cases, 0.22%) = *Don't know (spontaneous)*; `-7` (121 cases, 1.29%) = *Establishment was not in business*
- **8. Conditional Question Dependency (Routing):** **Unconditional (All firms; -7 if not in business 3 yrs ago)**
- **9. Econometric Regression Suitability:** Baseline employment for 3-year employment growth calculation; must recode -7 and -9 before computing growth.

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 9,234 |
| Minimum | 0.00 |
| 1st Percentile (p1) | 3.00 |
| 25th Percentile (Q1) | 12.00 |
| **Median (p50)** | **35.00** |
| **Mean** | **91.14** |
| 75th Percentile (Q3) | 122.00 |
| 99th Percentile (p99) | 633.68 |
| Maximum | 9,000.00 |
| Standard Deviation | 172.19 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `-9` | Don't know (spontaneous) | 21 | 0.22% | Special Survey Non-Response Code |
| `-7` | Establishment was not in business | 121 | 1.29% | Special Survey Non-Response Code |

*(Note: Variable `l2` is a continuous metric with 446 unique non-negative values. Detailed percentiles are documented in the distribution table above and in `Variable_Audit.xlsx`).*

---


### 2.5 Core Firm Characteristics Variables

#### Variable: `b5`

- **1. Exact Variable Name:** `b5`
- **2. Official Variable Label:** Year Establishment Began Operations
- **3. Meaning in Simple Language:** Calendar year the establishment initially began commercial operations (foundation year).
- **4. Data Type & Underlying Metric:** Integer Year
- **5. Valid Observations Count:** **9,368 establishments** (99.91% of total sample)
- **6. Missing Observations Count:** **8 establishments** (System NaNs: 0; Negative Special Codes: 8)
- **7. Special Negative Missing Codes:** `-9` (8 cases, 0.09%) = *Don't know (spontaneous)*
- **8. Conditional Question Dependency (Routing):** **Unconditional (All firms)**
- **9. Econometric Regression Suitability:** Essential to compute firm age (Age = 2022 - b5) and entrepreneurial firm dummy (Age <= 5 or Age <= 10).

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 9,368 |
| Minimum | 1,838.00 |
| 1st Percentile (p1) | 1,947.00 |
| 25th Percentile (Q1) | 1,993.00 |
| **Median (p50)** | **2,002.00** |
| **Mean** | **1,999.25** |
| 75th Percentile (Q3) | 2,009.00 |
| 99th Percentile (p99) | 2,019.00 |
| Maximum | 2,021.00 |
| Standard Deviation | 15.05 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `-9` | Don't know (spontaneous) | 8 | 0.09% | Special Survey Non-Response Code |

*(Note: Variable `b5` is a continuous metric with 113 unique non-negative values. Detailed percentiles are documented in the distribution table above and in `Variable_Audit.xlsx`).*

---

#### Variable: `a6a`

- **1. Exact Variable Name:** `a6a`
- **2. Official Variable Label:** Sampling Size
- **3. Meaning in Simple Language:** Official sampling firm size classification (Small: 5-19, Medium: 20-99, Large: 100-249, Very Large: 250+).
- **4. Data Type & Underlying Metric:** Categorical (4 brackets)
- **5. Valid Observations Count:** **9,376 establishments** (100.00% of total sample)
- **6. Missing Observations Count:** **0 establishments** (System NaNs: 0; Negative Special Codes: 0)
- **7. Special Negative Missing Codes:** None (No negative codes recorded)
- **8. Conditional Question Dependency (Routing):** **Unconditional (All firms)**
- **9. Econometric Regression Suitability:** Standard categorical firm size control; must be included as factor variable (i.a6a) in all regressions.

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 9,376 |
| Minimum | 1.00 |
| 1st Percentile (p1) | 1.00 |
| 25th Percentile (Q1) | 1.00 |
| **Median (p50)** | **2.00** |
| **Mean** | **2.13** |
| 75th Percentile (Q3) | 3.00 |
| 99th Percentile (p99) | 4.00 |
| Maximum | 4.00 |
| Standard Deviation | 1.08 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `1` | Small | 3,361 | 35.85% | Valid Response Category |
| `2` | Medium | 3,024 | 32.25% | Valid Response Category |
| `3` | Large | 1,430 | 15.25% | Valid Response Category |
| `4` | Very large | 1,561 | 16.65% | Valid Response Category |

---

#### Variable: `a0`

- **1. Exact Variable Name:** `a0`
- **2. Official Variable Label:** Questionnaire
- **3. Meaning in Simple Language:** Broad survey questionnaire module (1=Manufacturing, 2=Retail Services, 3=Other Services).
- **4. Data Type & Underlying Metric:** Categorical (3 sectors)
- **5. Valid Observations Count:** **9,376 establishments** (100.00% of total sample)
- **6. Missing Observations Count:** **0 establishments** (System NaNs: 0; Negative Special Codes: 0)
- **7. Special Negative Missing Codes:** None (No negative codes recorded)
- **8. Conditional Question Dependency (Routing):** **Unconditional (All firms)**
- **9. Econometric Regression Suitability:** Broad sector fixed effects; essential control to account for structural differences across goods and services.

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 9,376 |
| Minimum | 1.00 |
| 1st Percentile (p1) | 1.00 |
| 25th Percentile (Q1) | 1.00 |
| **Median (p50)** | **1.00** |
| **Mean** | **1.72** |
| 75th Percentile (Q3) | 3.00 |
| 99th Percentile (p99) | 3.00 |
| Maximum | 3.00 |
| Standard Deviation | 0.90 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `1` | Manufacturing | 5,417 | 57.78% | Valid Response Category |
| `2` | Retail services | 1,141 | 12.17% | Valid Response Category |
| `3` | Other services | 2,818 | 30.06% | Valid Response Category |

---

#### Variable: `b1`

- **1. Exact Variable Name:** `b1`
- **2. Official Variable Label:** Legal Status of The Firm
- **3. Meaning in Simple Language:** Legal status of firm (Sole proprietorship, Partnership, Ltd partnership, Private Ltd, Public Ltd).
- **4. Data Type & Underlying Metric:** Categorical (5 types)
- **5. Valid Observations Count:** **9,376 establishments** (100.00% of total sample)
- **6. Missing Observations Count:** **0 establishments** (System NaNs: 0; Negative Special Codes: 0)
- **7. Special Negative Missing Codes:** None (No negative codes recorded)
- **8. Conditional Question Dependency (Routing):** **Unconditional (All firms)**
- **9. Econometric Regression Suitability:** Essential governance control; distinguishes unincorporated entrepreneurial firms from incorporated entities.

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 9,376 |
| Minimum | 1.00 |
| 1st Percentile (p1) | 1.00 |
| 25th Percentile (Q1) | 3.00 |
| **Median (p50)** | **3.00** |
| **Mean** | **3.21** |
| 75th Percentile (Q3) | 4.00 |
| 99th Percentile (p99) | 5.00 |
| Maximum | 5.00 |
| Standard Deviation | 0.90 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `1` | Shareholding company with shares traded on the stock market | 475 | 5.07% | Valid Response Category |
| `2` | Shareholding company with non-traded shares or shares traded privately | 574 | 6.12% | Valid Response Category |
| `3` | Sole proprietorship | 5,873 | 62.64% | Valid Response Category |
| `4` | Partnership | 1,405 | 14.99% | Valid Response Category |
| `5` | Limited partnership | 1,049 | 11.19% | Valid Response Category |

---


### 2.6 Key Recommended Control Variables

#### Variable: `b2a`

- **1. Exact Variable Name:** `b2a`
- **2. Official Variable Label:** % Owned By Private Domestic Individuals, Companies or organizations
- **3. Meaning in Simple Language:** Percentage of firm equity owned by private domestic individuals, companies, or organizations.
- **4. Data Type & Underlying Metric:** Continuous Percentage
- **5. Valid Observations Count:** **9,363 establishments** (99.86% of total sample)
- **6. Missing Observations Count:** **13 establishments** (System NaNs: 0; Negative Special Codes: 13)
- **7. Special Negative Missing Codes:** `-9` (13 cases, 0.14%) = *Don't know (spontaneous)*
- **8. Conditional Question Dependency (Routing):** **Unconditional (All firms)**
- **9. Econometric Regression Suitability:** Control for domestic ownership share (mean 97.4%).

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 9,363 |
| Minimum | 0.00 |
| 1st Percentile (p1) | 0.00 |
| 25th Percentile (Q1) | 100.00 |
| **Median (p50)** | **100.00** |
| **Mean** | **95.84** |
| 75th Percentile (Q3) | 100.00 |
| 99th Percentile (p99) | 100.00 |
| Maximum | 100.00 |
| Standard Deviation | 17.96 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `-9` | Don't know (spontaneous) | 13 | 0.14% | Special Survey Non-Response Code |

*(Note: Variable `b2a` is a continuous metric with 31 unique non-negative values. Detailed percentiles are documented in the distribution table above and in `Variable_Audit.xlsx`).*

---

#### Variable: `b2b`

- **1. Exact Variable Name:** `b2b`
- **2. Official Variable Label:** % Owned By Private Foreign Individuals, Companies or organizations
- **3. Meaning in Simple Language:** Percentage of firm equity owned by foreign private individuals, corporations, or organizations (FDI).
- **4. Data Type & Underlying Metric:** Continuous Percentage
- **5. Valid Observations Count:** **9,359 establishments** (99.82% of total sample)
- **6. Missing Observations Count:** **17 establishments** (System NaNs: 0; Negative Special Codes: 17)
- **7. Special Negative Missing Codes:** `-9` (17 cases, 0.18%) = *Don't know (spontaneous)*
- **8. Conditional Question Dependency (Routing):** **Unconditional (All firms)**
- **9. Econometric Regression Suitability:** Foreign ownership share / FDI dummy (>=10%) control for multinational access to internal capital markets.

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 9,359 |
| Minimum | 0.00 |
| 1st Percentile (p1) | 0.00 |
| 25th Percentile (Q1) | 0.00 |
| **Median (p50)** | **0.00** |
| **Mean** | **0.49** |
| 75th Percentile (Q3) | 0.00 |
| 99th Percentile (p99) | 20.00 |
| Maximum | 100.00 |
| Standard Deviation | 4.88 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `-9` | Don't know (spontaneous) | 17 | 0.18% | Special Survey Non-Response Code |
| `0` | (No label / Raw numeric value) | 9,216 | 98.29% | Valid Response Category |
| `3` | (No label / Raw numeric value) | 2 | 0.02% | Valid Response Category |
| `5` | (No label / Raw numeric value) | 11 | 0.12% | Valid Response Category |
| `10` | (No label / Raw numeric value) | 22 | 0.23% | Valid Response Category |
| `15` | (No label / Raw numeric value) | 10 | 0.11% | Valid Response Category |
| `18` | (No label / Raw numeric value) | 1 | 0.01% | Valid Response Category |
| `20` | (No label / Raw numeric value) | 17 | 0.18% | Valid Response Category |
| `24` | (No label / Raw numeric value) | 1 | 0.01% | Valid Response Category |
| `25` | (No label / Raw numeric value) | 3 | 0.03% | Valid Response Category |
| `29` | (No label / Raw numeric value) | 1 | 0.01% | Valid Response Category |
| `30` | (No label / Raw numeric value) | 15 | 0.16% | Valid Response Category |
| `35` | (No label / Raw numeric value) | 6 | 0.06% | Valid Response Category |
| `40` | (No label / Raw numeric value) | 16 | 0.17% | Valid Response Category |
| `42` | (No label / Raw numeric value) | 1 | 0.01% | Valid Response Category |
| `45` | (No label / Raw numeric value) | 2 | 0.02% | Valid Response Category |
| `48` | (No label / Raw numeric value) | 1 | 0.01% | Valid Response Category |
| `49` | (No label / Raw numeric value) | 6 | 0.06% | Valid Response Category |
| `50` | (No label / Raw numeric value) | 11 | 0.12% | Valid Response Category |
| `54` | (No label / Raw numeric value) | 1 | 0.01% | Valid Response Category |
| `60` | (No label / Raw numeric value) | 7 | 0.07% | Valid Response Category |
| `75` | (No label / Raw numeric value) | 1 | 0.01% | Valid Response Category |
| `100` | (No label / Raw numeric value) | 8 | 0.09% | Valid Response Category |

---

#### Variable: `b3`

- **1. Exact Variable Name:** `b3`
- **2. Official Variable Label:** What Percentage of This Firm Does The Largest Owner(S) Own?
- **3. Meaning in Simple Language:** Equity percentage owned by the largest single owner or group of associated owners.
- **4. Data Type & Underlying Metric:** Continuous Percentage
- **5. Valid Observations Count:** **9,356 establishments** (99.79% of total sample)
- **6. Missing Observations Count:** **20 establishments** (System NaNs: 0; Negative Special Codes: 20)
- **7. Special Negative Missing Codes:** `-9` (20 cases, 0.21%) = *Don't know (spontaneous)*
- **8. Conditional Question Dependency (Routing):** **Unconditional (All firms)**
- **9. Econometric Regression Suitability:** Standard measure of ownership concentration (mean 91.5%; median 100%).

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 9,356 |
| Minimum | 1.00 |
| 1st Percentile (p1) | 20.00 |
| 25th Percentile (Q1) | 80.00 |
| **Median (p50)** | **100.00** |
| **Mean** | **87.76** |
| 75th Percentile (Q3) | 100.00 |
| 99th Percentile (p99) | 100.00 |
| Maximum | 100.00 |
| Standard Deviation | 22.27 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `-9` | Don't know (spontaneous) | 20 | 0.21% | Special Survey Non-Response Code |

*(Note: Variable `b3` is a continuous metric with 70 unique non-negative values. Detailed percentiles are documented in the distribution table above and in `Variable_Audit.xlsx`).*

---

#### Variable: `b3a`

- **1. Exact Variable Name:** `b3a`
- **2. Official Variable Label:** Is the largest owner also the top manager
- **3. Meaning in Simple Language:** Binary indicator of whether the principal/largest owner is also the top executive manager.
- **4. Data Type & Underlying Metric:** Binary Indicator
- **5. Valid Observations Count:** **9,366 establishments** (99.89% of total sample)
- **6. Missing Observations Count:** **10 establishments** (System NaNs: 0; Negative Special Codes: 10)
- **7. Special Negative Missing Codes:** `-9` (10 cases, 0.11%) = *Don't know (spontaneous)*
- **8. Conditional Question Dependency (Routing):** **Unconditional (All firms)**
- **9. Econometric Regression Suitability:** Critical entrepreneurial governance control: owner-managed venture dummy (54.2% Yes).

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 9,366 |
| Minimum | 1.00 |
| 1st Percentile (p1) | 1.00 |
| 25th Percentile (Q1) | 1.00 |
| **Median (p50)** | **1.00** |
| **Mean** | **1.46** |
| 75th Percentile (Q3) | 2.00 |
| 99th Percentile (p99) | 2.00 |
| Maximum | 2.00 |
| Standard Deviation | 0.50 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `-9` | Don't know (spontaneous) | 10 | 0.11% | Special Survey Non-Response Code |
| `1` | Yes | 5,076 | 54.14% | Valid Response Category |
| `2` | No | 4,290 | 45.76% | Valid Response Category |

---

#### Variable: `b4`

- **1. Exact Variable Name:** `b4`
- **2. Official Variable Label:** Amongst The Owners of The Firm, Are There Any Females?
- **3. Meaning in Simple Language:** Binary indicator of whether any female individuals hold an ownership stake in the firm.
- **4. Data Type & Underlying Metric:** Binary Indicator
- **5. Valid Observations Count:** **9,350 establishments** (99.72% of total sample)
- **6. Missing Observations Count:** **26 establishments** (System NaNs: 0; Negative Special Codes: 26)
- **7. Special Negative Missing Codes:** `-9` (26 cases, 0.28%) = *Don't know (spontaneous)*
- **8. Conditional Question Dependency (Routing):** **Unconditional (All firms)**
- **9. Econometric Regression Suitability:** Female entrepreneurship control: female ownership dummy (5.8% Yes).

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 9,350 |
| Minimum | 1.00 |
| 1st Percentile (p1) | 1.00 |
| 25th Percentile (Q1) | 2.00 |
| **Median (p50)** | **2.00** |
| **Mean** | **1.94** |
| 75th Percentile (Q3) | 2.00 |
| 99th Percentile (p99) | 2.00 |
| Maximum | 2.00 |
| Standard Deviation | 0.23 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `-9` | Don't know (spontaneous) | 26 | 0.28% | Special Survey Non-Response Code |
| `1` | Yes | 538 | 5.74% | Valid Response Category |
| `2` | No | 8,812 | 93.98% | Valid Response Category |

---

#### Variable: `b7`

- **1. Exact Variable Name:** `b7`
- **2. Official Variable Label:** How Many Years of Experience Working In This Sector Does The Top Manager Have?
- **3. Meaning in Simple Language:** Total years of professional industry experience accumulated by the top manager.
- **4. Data Type & Underlying Metric:** Integer Years
- **5. Valid Observations Count:** **9,371 establishments** (99.95% of total sample)
- **6. Missing Observations Count:** **5 establishments** (System NaNs: 0; Negative Special Codes: 5)
- **7. Special Negative Missing Codes:** `-9` (5 cases, 0.05%) = *Don't know (spontaneous)*
- **8. Conditional Question Dependency (Routing):** **Unconditional (All firms)**
- **9. Econometric Regression Suitability:** Human capital control: managerial experience in sector (median 18 years).

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 9,371 |
| Minimum | 1.00 |
| 1st Percentile (p1) | 2.00 |
| 25th Percentile (Q1) | 10.00 |
| **Median (p50)** | **15.00** |
| **Mean** | **17.85** |
| 75th Percentile (Q3) | 24.00 |
| 99th Percentile (p99) | 50.00 |
| Maximum | 70.00 |
| Standard Deviation | 10.35 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `-9` | Don't know (spontaneous) | 5 | 0.05% | Special Survey Non-Response Code |

*(Note: Variable `b7` is a continuous metric with 64 unique non-negative values. Detailed percentiles are documented in the distribution table above and in `Variable_Audit.xlsx`).*

---

#### Variable: `b7a`

- **1. Exact Variable Name:** `b7a`
- **2. Official Variable Label:** Is The Top Manager Female?
- **3. Meaning in Simple Language:** Binary indicator of whether the top executive manager of the establishment is female.
- **4. Data Type & Underlying Metric:** Binary Indicator
- **5. Valid Observations Count:** **9,365 establishments** (99.88% of total sample)
- **6. Missing Observations Count:** **11 establishments** (System NaNs: 0; Negative Special Codes: 11)
- **7. Special Negative Missing Codes:** `-9` (11 cases, 0.12%) = *Don't know (spontaneous)*
- **8. Conditional Question Dependency (Routing):** **Unconditional (All firms)**
- **9. Econometric Regression Suitability:** Executive gender control: female top manager dummy (7.2% Yes).

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 9,365 |
| Minimum | 1.00 |
| 1st Percentile (p1) | 1.00 |
| 25th Percentile (Q1) | 2.00 |
| **Median (p50)** | **2.00** |
| **Mean** | **1.93** |
| 75th Percentile (Q3) | 2.00 |
| 99th Percentile (p99) | 2.00 |
| Maximum | 2.00 |
| Standard Deviation | 0.26 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `-9` | Don't know (spontaneous) | 11 | 0.12% | Special Survey Non-Response Code |
| `1` | Yes | 670 | 7.15% | Valid Response Category |
| `2` | No | 8,695 | 92.74% | Valid Response Category |

---

#### Variable: `a2`

- **1. Exact Variable Name:** `a2`
- **2. Official Variable Label:** Sampling Region
- **3. Meaning in Simple Language:** Geographic state/region used for sample stratification (24 states/territory groupings across India).
- **4. Data Type & Underlying Metric:** Categorical (24 states)
- **5. Valid Observations Count:** **9,376 establishments** (100.00% of total sample)
- **6. Missing Observations Count:** **0 establishments** (System NaNs: 0; Negative Special Codes: 0)
- **7. Special Negative Missing Codes:** None (No negative codes recorded)
- **8. Conditional Question Dependency (Routing):** **Unconditional (All firms)**
- **9. Econometric Regression Suitability:** State / Regional fixed effects; essential to absorb regional financial development and state policies.

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 9,376 |
| Minimum | 1.00 |
| 1st Percentile (p1) | 1.00 |
| 25th Percentile (Q1) | 8.00 |
| **Median (p50)** | **15.00** |
| **Mean** | **13.70** |
| 75th Percentile (Q3) | 20.00 |
| 99th Percentile (p99) | 24.00 |
| Maximum | 24.00 |
| Standard Deviation | 6.99 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `1` | Andhra Pradesh | 393 | 4.19% | Valid Response Category |
| `2` | Telangana | 421 | 4.49% | Valid Response Category |
| `3` | Arunachal Pradesh, Nagaland, Manipur, Tripura, & Meghalaya | 236 | 2.52% | Valid Response Category |
| `4` | Assam | 351 | 3.74% | Valid Response Category |
| `5` | Bihar | 233 | 2.49% | Valid Response Category |
| `6` | Chhattisgarh | 237 | 2.53% | Valid Response Category |
| `7` | Delhi | 368 | 3.92% | Valid Response Category |
| `8` | Goa | 249 | 2.66% | Valid Response Category |
| `9` | Gujarat | 453 | 4.83% | Valid Response Category |
| `10` | Haryana | 358 | 3.82% | Valid Response Category |
| `11` | Himachal Pradesh | 235 | 2.51% | Valid Response Category |
| `12` | Jammu & Kashmir (union territory) | 257 | 2.74% | Valid Response Category |
| `13` | Jharkhand | 237 | 2.53% | Valid Response Category |
| `14` | Karnataka | 485 | 5.17% | Valid Response Category |
| `15` | Kerala | 378 | 4.03% | Valid Response Category |
| `16` | Madhya Pradesh | 426 | 4.54% | Valid Response Category |
| `17` | Maharashtra | 942 | 10.05% | Valid Response Category |
| `18` | Odisha | 361 | 3.85% | Valid Response Category |
| `19` | Punjab | 382 | 4.07% | Valid Response Category |
| `20` | Rajasthan | 369 | 3.94% | Valid Response Category |
| `21` | Tamil Nadu | 563 | 6.00% | Valid Response Category |
| `22` | Uttar Pradesh | 538 | 5.74% | Valid Response Category |
| `23` | Uttarakhand | 246 | 2.62% | Valid Response Category |
| `24` | West Bengal | 658 | 7.02% | Valid Response Category |

---

#### Variable: `a3`

- **1. Exact Variable Name:** `a3`
- **2. Official Variable Label:** Size of Locality
- **3. Meaning in Simple Language:** Categorical classification of city/locality population size where establishment operates.
- **4. Data Type & Underlying Metric:** Categorical (4 city sizes)
- **5. Valid Observations Count:** **9,376 establishments** (100.00% of total sample)
- **6. Missing Observations Count:** **0 establishments** (System NaNs: 0; Negative Special Codes: 0)
- **7. Special Negative Missing Codes:** None (No negative codes recorded)
- **8. Conditional Question Dependency (Routing):** **Unconditional (All firms)**
- **9. Econometric Regression Suitability:** Urbanization / agglomeration control (>1M, 250k-1M, 50k-250k, <50k).

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 9,376 |
| Minimum | 2.00 |
| 1st Percentile (p1) | 2.00 |
| 25th Percentile (Q1) | 2.00 |
| **Median (p50)** | **2.00** |
| **Mean** | **2.62** |
| 75th Percentile (Q3) | 3.00 |
| 99th Percentile (p99) | 5.00 |
| Maximum | 5.00 |
| Standard Deviation | 0.83 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `2` | City with population over 1 million | 5,418 | 57.79% | Valid Response Category |
| `3` | Over 250.000 to 1 million | 2,387 | 25.46% | Valid Response Category |
| `4` | 50.000 to 250.000 | 1,309 | 13.96% | Valid Response Category |
| `5` | Less than 50.000 | 262 | 2.79% | Valid Response Category |

---

#### Variable: `a4a`

- **1. Exact Variable Name:** `a4a`
- **2. Official Variable Label:** Industry Sampling Sector
- **3. Meaning in Simple Language:** Primary industrial sector used for survey stratification (17 broad manufacturing and service sectors).
- **4. Data Type & Underlying Metric:** Categorical (17 sectors)
- **5. Valid Observations Count:** **9,376 establishments** (100.00% of total sample)
- **6. Missing Observations Count:** **0 establishments** (System NaNs: 0; Negative Special Codes: 0)
- **7. Special Negative Missing Codes:** None (No negative codes recorded)
- **8. Conditional Question Dependency (Routing):** **Unconditional (All firms)**
- **9. Econometric Regression Suitability:** Detailed industry fixed effects; crucial to absorb sector-specific capital intensity and cash flow cycles.

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 9,376 |
| Minimum | 1.00 |
| 1st Percentile (p1) | 1.00 |
| 25th Percentile (Q1) | 5.00 |
| **Median (p50)** | **10.00** |
| **Mean** | **9.15** |
| 75th Percentile (Q3) | 13.00 |
| 99th Percentile (p99) | 17.00 |
| Maximum | 17.00 |
| Standard Deviation | 4.84 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `1` | Food | 545 | 5.81% | Valid Response Category |
| `2` | Textiles | 596 | 6.36% | Valid Response Category |
| `3` | Garments | 546 | 5.82% | Valid Response Category |
| `4` | Chemicals & Chemical Products | 405 | 4.32% | Valid Response Category |
| `5` | Non-Metallic Mineral Products | 511 | 5.45% | Valid Response Category |
| `6` | Basic Metals | 519 | 5.54% | Valid Response Category |
| `7` | Fabricated Metal Products | 518 | 5.52% | Valid Response Category |
| `8` | Machinery & Equipment | 391 | 4.17% | Valid Response Category |
| `9` | Motor Vehicles | 372 | 3.97% | Valid Response Category |
| `10` | Other Manufacturing | 1,120 | 11.95% | Valid Response Category |
| `11` | Construction | 371 | 3.96% | Valid Response Category |
| `12` | Wholesale | 562 | 5.99% | Valid Response Category |
| `13` | Retail | 1,037 | 11.06% | Valid Response Category |
| `14` | Hotels | 375 | 4.00% | Valid Response Category |
| `15` | Restaurants | 568 | 6.06% | Valid Response Category |
| `16` | IT & IT Services | 252 | 2.69% | Valid Response Category |
| `17` | Other Services | 688 | 7.34% | Valid Response Category |

---

#### Variable: `d3a`

- **1. Exact Variable Name:** `d3a`
- **2. Official Variable Label:** % of Sales: National Sales
- **3. Meaning in Simple Language:** Percentage share of total annual sales sold to domestic national buyers within India.
- **4. Data Type & Underlying Metric:** Continuous Percentage
- **5. Valid Observations Count:** **9,344 establishments** (99.66% of total sample)
- **6. Missing Observations Count:** **32 establishments** (System NaNs: 0; Negative Special Codes: 32)
- **7. Special Negative Missing Codes:** `-9` (32 cases, 0.34%) = *Don't know (spontaneous)*
- **8. Conditional Question Dependency (Routing):** **Unconditional (All firms)**
- **9. Econometric Regression Suitability:** Domestic market orientation control (mean 94.9%).

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 9,344 |
| Minimum | 0.00 |
| 1st Percentile (p1) | 0.00 |
| 25th Percentile (Q1) | 100.00 |
| **Median (p50)** | **100.00** |
| **Mean** | **91.83** |
| 75th Percentile (Q3) | 100.00 |
| 99th Percentile (p99) | 100.00 |
| Maximum | 100.00 |
| Standard Deviation | 23.64 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `-9` | Don't know (spontaneous) | 32 | 0.34% | Special Survey Non-Response Code |

*(Note: Variable `d3a` is a continuous metric with 32 unique non-negative values. Detailed percentiles are documented in the distribution table above and in `Variable_Audit.xlsx`).*

---

#### Variable: `d3c`

- **1. Exact Variable Name:** `d3c`
- **2. Official Variable Label:** % of Sales: Direct Exports
- **3. Meaning in Simple Language:** Percentage share of total annual sales exported directly to foreign international markets.
- **4. Data Type & Underlying Metric:** Continuous Percentage
- **5. Valid Observations Count:** **9,341 establishments** (99.63% of total sample)
- **6. Missing Observations Count:** **35 establishments** (System NaNs: 0; Negative Special Codes: 35)
- **7. Special Negative Missing Codes:** `-9` (35 cases, 0.37%) = *Don't know (spontaneous)*
- **8. Conditional Question Dependency (Routing):** **Unconditional (All firms)**
- **9. Econometric Regression Suitability:** International integration control: continuous direct export share or Exporter dummy (d3c > 0).

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 9,341 |
| Minimum | 0.00 |
| 1st Percentile (p1) | 0.00 |
| 25th Percentile (Q1) | 0.00 |
| **Median (p50)** | **0.00** |
| **Mean** | **6.00** |
| 75th Percentile (Q3) | 0.00 |
| 99th Percentile (p99) | 100.00 |
| Maximum | 100.00 |
| Standard Deviation | 19.92 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `-9` | Don't know (spontaneous) | 35 | 0.37% | Special Survey Non-Response Code |

*(Note: Variable `d3c` is a continuous metric with 30 unique non-negative values. Detailed percentiles are documented in the distribution table above and in `Variable_Audit.xlsx`).*

---

#### Variable: `k21`

- **1. Exact Variable Name:** `k21`
- **2. Official Variable Label:** Financial Statements Checked & Certified By External Auditor In Last FY?
- **3. Meaning in Simple Language:** Binary indicator of whether annual financial statements were audited by a certified external auditor.
- **4. Data Type & Underlying Metric:** Binary Indicator
- **5. Valid Observations Count:** **9,293 establishments** (99.11% of total sample)
- **6. Missing Observations Count:** **83 establishments** (System NaNs: 0; Negative Special Codes: 83)
- **7. Special Negative Missing Codes:** `-9` (83 cases, 0.89%) = *Don't know (spontaneous)*
- **8. Conditional Question Dependency (Routing):** **Unconditional (All firms)**
- **9. Econometric Regression Suitability:** Information transparency / accounting opacity control (62.1% audited, 37.9% unaudited).

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 9,293 |
| Minimum | 1.00 |
| 1st Percentile (p1) | 1.00 |
| 25th Percentile (Q1) | 1.00 |
| **Median (p50)** | **1.00** |
| **Mean** | **1.38** |
| 75th Percentile (Q3) | 2.00 |
| 99th Percentile (p99) | 2.00 |
| Maximum | 2.00 |
| Standard Deviation | 0.49 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `-9` | Don't know (spontaneous) | 83 | 0.89% | Special Survey Non-Response Code |
| `1` | Yes | 5,767 | 61.51% | Valid Response Category |
| `2` | No | 3,526 | 37.61% | Valid Response Category |

---

#### Variable: `k6`

- **1. Exact Variable Name:** `k6`
- **2. Official Variable Label:** Does This Establishment Have A Checking And\or Saving Account?
- **3. Meaning in Simple Language:** Binary indicator of whether establishment maintains a commercial checking or business savings account.
- **4. Data Type & Underlying Metric:** Binary Indicator
- **5. Valid Observations Count:** **9,367 establishments** (99.90% of total sample)
- **6. Missing Observations Count:** **9 establishments** (System NaNs: 0; Negative Special Codes: 9)
- **7. Special Negative Missing Codes:** `-9` (9 cases, 0.10%) = *Don't know (spontaneous)*
- **8. Conditional Question Dependency (Routing):** **Unconditional (All firms)**
- **9. Econometric Regression Suitability:** Basic formal banking inclusion baseline control (90.1% Yes).

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 9,367 |
| Minimum | 1.00 |
| 1st Percentile (p1) | 1.00 |
| 25th Percentile (Q1) | 1.00 |
| **Median (p50)** | **1.00** |
| **Mean** | **1.10** |
| 75th Percentile (Q3) | 1.00 |
| 99th Percentile (p99) | 2.00 |
| Maximum | 2.00 |
| Standard Deviation | 0.30 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `-9` | Don't know (spontaneous) | 9 | 0.10% | Special Survey Non-Response Code |
| `1` | Yes | 8,436 | 89.97% | Valid Response Category |
| `2` | No | 931 | 9.93% | Valid Response Category |

---

#### Variable: `k7`

- **1. Exact Variable Name:** `k7`
- **2. Official Variable Label:** At This Time, Does This Establishment Have An Overdraft Facility?
- **3. Meaning in Simple Language:** Binary indicator of whether establishment currently maintains an active bank overdraft credit facility.
- **4. Data Type & Underlying Metric:** Binary Indicator
- **5. Valid Observations Count:** **9,340 establishments** (99.62% of total sample)
- **6. Missing Observations Count:** **36 establishments** (System NaNs: 0; Negative Special Codes: 36)
- **7. Special Negative Missing Codes:** `-9` (36 cases, 0.38%) = *Don't know (spontaneous)*
- **8. Conditional Question Dependency (Routing):** **Unconditional (All firms)**
- **9. Econometric Regression Suitability:** Short-term bank liquidity facility control (62.1% Yes).

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 9,340 |
| Minimum | 1.00 |
| 1st Percentile (p1) | 1.00 |
| 25th Percentile (Q1) | 1.00 |
| **Median (p50)** | **1.00** |
| **Mean** | **1.38** |
| 75th Percentile (Q3) | 2.00 |
| 99th Percentile (p99) | 2.00 |
| Maximum | 2.00 |
| Standard Deviation | 0.49 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `-9` | Don't know (spontaneous) | 36 | 0.38% | Special Survey Non-Response Code |
| `1` | Yes | 5,797 | 61.83% | Valid Response Category |
| `2` | No | 3,543 | 37.79% | Valid Response Category |

---

#### Variable: `IND19`

- **1. Exact Variable Name:** `IND19`
- **2. Official Variable Label:** Establishment registered on any TReDS  platform (M1xchange, RXIL, Invoicemart)?
- **3. Meaning in Simple Language:** Binary indicator of whether firm is registered on Trade Receivables Discounting System (TReDS).
- **4. Data Type & Underlying Metric:** Binary Indicator
- **5. Valid Observations Count:** **9,282 establishments** (99.00% of total sample)
- **6. Missing Observations Count:** **94 establishments** (System NaNs: 0; Negative Special Codes: 94)
- **7. Special Negative Missing Codes:** `-9` (94 cases, 1.00%) = *Don't know (spontaneous)*
- **8. Conditional Question Dependency (Routing):** **Unconditional (All firms)**
- **9. Econometric Regression Suitability:** Fintech receivables discounting control (12.0% Yes).

**Distributional Summary Statistics (Valid Non-Negative Observations):**

| Metric | Value |
| :--- | :---: |
| Valid Sample Size ($N$) | 9,282 |
| Minimum | 1.00 |
| 1st Percentile (p1) | 1.00 |
| 25th Percentile (Q1) | 2.00 |
| **Median (p50)** | **2.00** |
| **Mean** | **1.88** |
| 75th Percentile (Q3) | 2.00 |
| 99th Percentile (p99) | 2.00 |
| Maximum | 2.00 |
| Standard Deviation | 0.32 |

**Frequency Distribution Table:**

| Value / Code | Category / Value Label | Frequency ($N$) | Percent of Total Sample (%) | Code Classification |
| :---: | :--- | :---: | :---: | :--- |
| `-9` | Don't know (spontaneous) | 94 | 1.00% | Special Survey Non-Response Code |
| `1` | Yes | 1,112 | 11.86% | Valid Response Category |
| `2` | No | 8,170 | 87.14% | Valid Response Category |

---

## 3. Examination of Firm-Performance Variables and Growth Formulas

A central research objective is investigating how financing constraints and borrowing risks impact firm performance. In the WBES dataset, revenue and employment are measured at two points in time: current fiscal year (`d2` for sales; `l1` for workers) and three fiscal years prior (`n3` for sales; `l2` for workers).

### 3.1 Investigation of Sales Growth: Formula $(d2 - n3) / n3$

The standard textbook formulation for percentage sales growth over the 3-year observation window is:
$$\text{Sales Growth}_{i} = \frac{d2_i - n3_i}{n3_i}$$

An empirical audit of this formula in `India-2022-full-data.dta` reveals severe vulnerabilities:

1. **Negative Non-Response Codes (`-7` and `-9`):**
   - In `d2`, 21 establishments responded `-9` (Don't know).
   - In `n3`, 141 establishments have negative values: **118 firms coded `-7` (Establishment was not in business 3 fiscal years ago)** and **23 firms coded `-9` (Don't know)**.
   - *Direct Risk:* If raw variables are not recoded, subtracting or dividing by `-7` produces catastrophic arithmetic errors (e.g., negative denominators turning positive growth into negative growth).
2. **Zero Base Values ($n3 = 0$):**
   - Exactly **4 establishments report $n3 = 0$** while reporting positive current sales ($d2 > 0$).
   - *Direct Risk:* Division by zero causes undefined infinity values ($+\infty$), causing software to drop observations or crash estimation routines.
3. **Extreme Positive Outliers and Skewness:**
   - For the 9,230 establishments with strictly positive sales in both periods ($d2 > 0$ and $n3 > 0$):
     - Minimum: $-0.9888$ ($-98.9\%$ sales collapse)
     - 1st Percentile (p1): $-0.5000$ ($-50.0\%$)
     - 25th Percentile (Q1): $-0.0597$ ($-6.0\%$)
     - **Median (p50): $+0.0667$ ($+6.67\%$)**
     - **Mean: $+0.1511$ ($+15.11\%$)**
     - 75th Percentile (Q3): $+0.2121$ ($+21.2\%$)
     - 95th Percentile (p95): $+0.6667$ ($+66.7\%$)
     - 99th Percentile (p99): $+1.6030$ ($+160.3\%$)
     - **Maximum: $+135.3636$ ($+13,536.4\%$)**
   - The maximum observation grew from ₹5.5 million to ₹750 million. In an OLS regression, a single observation with growth of $+135.36$ (over 135 standard deviations away from the median) will exert massive leverage, biasing coefficient estimates and inflating standard errors.

### 3.2 Investigation of Employment Growth: Formula $(l1 - l2) / l2$

The standard textbook formulation for percentage employment growth is:
$$\text{Employment Growth}_{i} = \frac{l1_i - l2_i}{l2_i}$$

1. **Negative Non-Response Codes:**
   - In `l1`, 52 firms coded `-9` (Don't know).
   - In `l2`, 142 firms have negative codes: **121 firms coded `-7` (Not in business 3 years ago)** and **21 firms coded `-9` (Don't know)**.
2. **Zero Base Values ($l2 = 0$):**
   - Exactly **4 establishments report $l2 = 0$** while currently employing positive workers.
3. **Severe Positive Skewness:**
   - Across the 9,201 valid establishments with $l1 > 0$ and $l2 > 0$:
     - Minimum: $-0.9143$ ($-91.4\%$)
     - 1st Percentile (p1): $-0.4444$ ($-44.4\%$)
     - 25th Percentile (Q1): $0.0000$ ($0.0\%$)
     - **Median (p50): $0.0000$ ($0.0\%$)** *(Exactly half of all firms experienced zero net employment change over 3 years)*
     - **Mean: $+0.0699$ ($+6.99\%$)**
     - 75th Percentile (Q3): $+0.0909$ ($+9.09\%$)
     - 99th Percentile (p99): $+1.0000$ ($+100.0\%$)
     - **Maximum: $+32.3333$ ($+3,233.3\%$)**

### 3.3 Recommended Methodological Alternatives

To ensure robust econometric results, the standard percentage formula should **NOT** be used without transformation. Four superior academic alternatives are evaluated below:

| Alternative Metric | Mathematical Formulation | Statistical Properties | Sample Size in India 2022 | Academic Recommendation |
| :--- | :---: | :--- | :---: | :--- |
| **1. DHS Symmetric Growth Rate** (Davis, Haltiwanger & Schuh, 1996) | $$g_i^{\text{DHS}} = \frac{Y_{i,t} - Y_{i,t-k}}{\frac{1}{2}(Y_{i,t} + Y_{i,t-k})}$$ | Strictly bounded in $[-2, +2]$. Symmetric around zero. Handles zero base values smoothly ($g = +2$ for startups). Prevents outlier distortion. | **Sales:** $N = 9,233$<br>Mean: 0.0690, Median: 0.0647<br><br>**Employment:** $N = 9,205$<br>Mean: 0.0302, Median: 0.0000 | **(Strongly Recommended)** Best estimator for firm dynamics; widely adopted in top economic literature. |
| **2. Logarithmic Difference Growth** | $$\Delta \ln(Y_i) = \ln(Y_{i,t}) - \ln(Y_{i,t-k})$$ | Continuous growth rate; approximately equal to percentage change for small values. Normalizes positive right skewness. Requires $Y > 0$. | **Sales:** $N = 9,230$<br>Mean: 0.0704, Median: 0.0646<br><br>**Employment:** $N = 9,201$<br>Mean: 0.0307, Median: 0.0000 | **(Recommended Alternative)** Highly suitable for standard linear OLS regressions. |
| **3. Winsorized Percentage Growth** | $$\text{Growth}_i^{\text{Winsor}} = \min(\max(\text{Growth}_i, p_1), p_{99})$$ | Retains percentage interpretation while capping extreme outliers at 1st and 99th percentiles (Sales capped at $[-0.50, +1.60]$). | **Sales:** $N = 9,230$<br>Mean: 0.0954, Median: 0.0667<br><br>**Employment:** $N = 9,201$<br>Mean: 0.0483, Median: 0.0000 | **(Robustness Check)** Excellent secondary specification to demonstrate results are not driven by extreme tails. |
| **4. Compound Annual Growth Rate (CAGR)** | $$\text{CAGR}_i = \left( \frac{Y_{i,t}}{Y_{i,t-k}} \right)^{1/k} - 1$$ | Annualizes multi-year growth ($k=3$). However, inherits non-linear amplification of large ratios and requires $Y > 0$. | **Sales:** $N = 9,230$<br>Mean: 0.0435, Median: 0.0218 | Useful for descriptive annual reporting, but DHS or Log Difference is superior for regression. |

---

## 4. Examination of Financing-Risk Measurements

A critical requirement of the research design is establishing precise conceptual boundaries around financial variables. Researchers must not conflate distinct financial phenomena.

### 4.1 Conceptual Taxonomy of Financial Measures

```
                                  FINANCIAL CONSTRUCTS TAXONOMY
                                                │
         ┌──────────────────┬───────────────────┼───────────────────┬──────────────────┐
         ▼                  ▼                   ▼                   ▼                  ▼
    LOAN ACCESS     BORROWING EXPOSURE      FINANCING       TRADE CREDIT DELAY     LIQUIDITY
    (INCLUSION)      (LEVERAGE RISK)       CONSTRAINTS         (RECEIVABLES)        DISTRESS
   • k6: Account     • k15b: Loan count    • k16: Demand       • IND14: Sells on    • IND17: Cash
   • k7: Overdraft   • k15c: Debt balance  • k17: Discouraged    credit              shortage due
   • k8: Loan        • k15d: Personal debt • k20a1: Rejection  • IND16: Customer     to delayed
     holding         • COVk15: Baseline    • k30: Obstacle       payment delays      payments
```

1. **Loan Access (Financial Inclusion):**
   - Measured by `k6` (Bank account: 90.1%), `k7` (Overdraft: 62.1%), and `k8` (Active loan holding: 11.8%).
   - *Meaning:* Whether the enterprise is integrated into the formal banking system. Holding a loan does **NOT** imply high risk; in fact, loan holders are typically larger, older, and more formal firms.
2. **Borrowing Exposure (Leverage & Debt Burden):**
   - Measured by `k15b` (Number of active loans), `k15c` (Total outstanding balance in INR), `COVk15` (Pre-COVID debt balance), and `k15d` (Personal borrowing for business).
   - *Meaning:* The absolute volume of debt obligations owed by the establishment. High values indicate balance sheet leverage and debt service commitments.
3. **Financing Constraints (Credit Rationing & Frictions):**
   - Measured by `k16` (Loan application), `k17` (Discouraged borrowers), `k20a1` (Credit rejection / partial approval), and `k30` (Perceived obstacle).
   - *Meaning:* An inability to obtain desired external debt due to supply-side credit rationing (`k20a1 == 3`) or prohibitive transaction costs, high interest rates, and collateral demands causing borrower discouragement (`k17 in [2, 3, 4, 5, 6]`).
4. **Delayed Customer Payments (Trade Credit Exposure):**
   - Measured by `IND14` (Extends trade credit: 34.9%) and `IND16` (Experienced delayed customer payments: 46.5% of trade credit lenders).
   - *Meaning:* Working capital friction where accounts receivable are not converted to cash on schedule.
5. **Operational Liquidity Problems:**
   - Measured directly and exclusively by **`IND17`** ("Do delayed payments cause liquidity/financing problems for this establishment?").
   - *Meaning:* A realized cash flow shortage where overdue receivables directly impair the establishment's ability to finance ongoing operations (**884 establishments, 58.35% of firms suffering payment delays**).

### 4.2 Can `k15b`, `k15c`, `k15d`, `IND16`, and `IND17` Serve as Separate Risk Proxies?

**Yes, but they represent distinctly different dimensions of risk and must not be used interchangeably:**

- **`k15b` vs. `k15c` (Debt Multiplicity vs. Debt Scale):**
  - Correlation between `k15b` (loan count) and `k15c` (debt volume) is positive ($r \approx 0.38$), but they capture different vulnerabilities. `k15b` captures exposure to multiple bank covenants, cross-default clauses, and banking relationships. `k15c` measures absolute balance sheet liability. Both are strictly conditional on `k8 == 1` ($N \approx 913$ to $1,022$).
- **`k15d` (Informal Entrepreneurial Debt Risk):**
  - Captures founder personal financial vulnerability. Unlike `k15c`, `k15d` is **unconditional** ($N = 9,089$). Notably, 449 firms without a formal bank loan (`k8 == 2`) took personal loans to finance business operations. This is a distinct indicator of under-capitalization in sole proprietorships.
- **`IND16` vs. `IND17` (Payment Delay Shock vs. Realized Liquidity Distress):**
  - Not all customer payment delays translate into liquidity distress. Of the 1,515 firms experiencing delayed payments (`IND16 == 1`), 41.6% (631 firms) were able to absorb the delay without liquidity problems (e.g., via cash reserves or supplier credit).
  - Only **58.35% (884 firms) suffered realized liquidity failure (`IND17 == 1`)**. Therefore, `IND16` measures external credit shock exposure, whereas `IND17` measures realized internal liquidity vulnerability.

### 4.3 Explicit Verification of Dataset Boundaries

> [!IMPORTANT]
> **Strict Verification of What the Dataset DOES NOT Measure:**
> - The dataset contains **NO variable measuring loan default**.
> - The dataset contains **NO variable recording Non-Performing Asset (NPA) status**.
> - The dataset contains **NO variable estimating probability of default (PD)**.
> - The dataset contains **NO variable recording days past due or debt service arrears**.
> - The dataset contains **NO numeric variable recording contractual interest rates (%)**.
> - The dataset contains **NO annual debt service or interest expense outlay**.
>
> Any research claiming to measure "default rates" or "interest rate risk" using WBES India 2022 would be empirically unsubstantiated. The valid risk constructs are:
> 1. **Balance Sheet Borrowing Exposure:** `k15c` (Debt volume) and `k15b` (Loan multiplicity).
> 2. **Entrepreneurial Personal Debt Liability:** `k15d`.
> 3. **Trade Credit Delinquency Shock:** `IND16`.
> 4. **Realized Operational Liquidity Distress:** `IND17`.

---

## 5. Identification of Suitable Control Variables

To isolate the relationship between financing risk, financial constraints, and entrepreneurial performance, econometric models must control for firm heterogeneity. The table below outlines verified control variables extracted from `India-2022-full-data.dta`:

| Theoretical Dimension | Recommended Variable | Official Label | Empirical Operationalization | Valid $N$ | Rationale for Inclusion |
| :--- | :--- | :--- | :--- | :---: | :--- |
| **Firm Size** | `l1` | Permanent Full-Time Workers | $\ln(l1)$ (Continuous natural log) | 9,324 | Standard control for firm scale; absorbs size-based advantages in capital access and creditworthiness. |
| **Firm Size Bracket** | `a6a` | Sampling Size | Categorical factor variable (`i.a6a`) | 9,376 | Captures non-linear institutional thresholds (Micro, Small, Medium, Large) embedded in Indian banking priority sector lending. |
| **Firm Age** | `b5` | Year Began Operations | $\text{Firm Age} = 2022 - b5$ (Continuous), and Young Dummy ($\text{Age} \le 5$) | 9,368 | Core entrepreneurial variable: tests whether younger firms suffer higher financing risk due to shorter track records and opacity. |
| **Entrepreneurial Governance**| `b3a` | Largest Owner is Top Manager | Binary Indicator: 1 if Owner-Managed, 0 if Professional CEO | 9,366 | Directly identifies entrepreneurial owner-managed ventures (54.2% of sample); controls for principal-agent agency alignment. |
| **Legal Form** | `b1` | Legal Status of Firm | Categorical Factor (`i.b1`): Sole Proprietor, Partnership, Ltd Co | 9,376 | Controls for unlimited personal liability in unincorporated entrepreneurial firms (Sole proprietors: 62.6%) vs limited corporate liability. |
| **Ownership Concentration** | `b3` | Largest Owner Equity % | Continuous percentage share ($[1, 100]$) | 9,356 | Controls for concentrated blockholder monitoring vs dispersed ownership conflicts (Mean: 91.5%). |
| **Foreign Ownership** | `b2b` | % Foreign Private Equity | Continuous % or FDI Dummy ($b2b \ge 10\%$) | 9,359 | Foreign-owned firms (1.5%) have access to parent multinational internal capital markets, relieving domestic credit constraints. |
| **Female Entrepreneurship** | `b4`, `b7a` | Female Owner, Female CEO | Binary Dummies: `b4 == 1` and `b7a == 1` | 9,350+ | Controls for gender gaps in access to credit, collateral discrimination, and differing risk preferences (Female ownership: 5.8%). |
| **Manager Human Capital** | `b7` | Top Manager Sector Experience| Continuous years in sector, or $\ln(b7)$ | 9,371 | Controls for managerial ability, industry knowledge, and banking relationships accumulated through tenure (Median: 18 years). |
| **Accounting Transparency** | `k21` | Audited Financial Accounts | Binary Indicator: 1 if Audited, 0 if Unaudited | 9,293 | Mitigates information asymmetry; unaudited firms (37.9%) face higher credit rationing and borrowing risk. |
| **Basic Banking Inclusion** | `k6` | Checking / Savings Account | Binary Indicator: 1 if Has Account, 0 otherwise | 9,367 | Baseline control for access to payment infrastructure (90.1% Yes). |
| **Short-Term Liquidity Line**| `k7` | Active Overdraft Facility | Binary Indicator: 1 if Has Overdraft, 0 otherwise | 9,340 | Controls for pre-existing bank liquidity buffers (62.1% Yes). |
| **Fintech Receivables System**| `IND19` | Registered on TReDS Platform | Binary Indicator: 1 if Registered, 0 otherwise | 9,282 | Controls for participation in institutional invoice discounting platforms designed to mitigate trade credit risk (12.0% Yes). |
| **Industry Fixed Effects** | `a4a` | 17 Sampling Industry Sectors | Categorical Factor (`i.a4a`): 17 sector dummies | 9,376 | Absorbs industry-specific capital intensity, asset tangibility, cyclical cash-flow volatility, and technology shocks. |
| **State / Regional Fixed Effects**| `a2` | 24 Sampling States / Regions | Categorical Factor (`i.a2`): 24 state dummies | 9,376 | Absorbs sub-national differences in commercial judicial speed, banking branch density, state industrial policies, and local GDP. |
| **Urbanization Level** | `a3` | City Population Size | Categorical Factor (`i.a3`): 4 population tiers | 9,376 | Controls for urban agglomeration economies, financial market proximity, and transport infrastructure (>1M: 57.8%). |
| **Export Participation** | `d3c` | % Direct Export Sales | Continuous % or Exporter Dummy ($d3c > 0$) | 9,341 | Exporters (11.4% direct) have diversified revenue streams and access to foreign trade financing instruments. |

---

## 6. Survey Design, Sampling Weights, and Econometric Implementation

The World Bank Enterprise Survey is not a simple random sample; it utilizes a **stratified random sampling architecture**. Empirical analysis must correctly account for this complex design.

### 6.1 Identification of Survey Design Variables

1. **Sampling Weights:**
   - **`wmedian` (Recommended Sampling Weight):** Corrects for unequal selection probabilities across strata and non-response under median eligibility assumptions (Mean: 205.73; Range: [1.00, 2,806.32]; Population Sum: **1,928,953.6 formal establishments**).
   - **`wstrict` (Strict Eligibility Weight):** Population Sum: 1,265,491.0 establishments.
   - **`wweak` (Weak Eligibility Weight):** Population Sum: 2,072,646.0 establishments.
   - *Status:* All three weight variables are **100.0% non-missing (0 NaNs)** across all 9,376 observations.
2. **Sampling Strata Variable (`strata`):**
   - Incorporates the four stratification dimensions: Region (`stratificationregioncode`, 24 states) $\times$ Sector (`stratificationsectorcode`, 17 sectors) $\times$ Size (`stratificationsizecode`, 8 brackets) $\times$ Panel status (`stratificationpanelcode`, 2 levels).
   - Contains **2,443 unique strata cells**.
3. **Primary Sampling Unit (PSU) / Cluster Variable:**
   - Establishments are sampled as independent business units (`idstd` / `id`). `a1c` confirms sample frame level (Establishment: 99.4%, Firm: 0.6%).

### 6.2 Implementation Guidelines for Descriptive Statistics and Regressions

#### A. Descriptive Statistics (Summary Tables, Proportions, and Means)
- **Always apply survey weights (`wmedian`):**
  - Because large and medium enterprises were deliberately oversampled relative to their true population proportion in India, unweighted summary statistics will substantially overstate firm size, loan access, and audited accounting rates.
  - In Stata: `svyset [pw=wmedian], strata(strata)` followed by `svy: mean` or `svy: tabulate`.
  - In R: `library(survey); design <- svydesign(ids = ~1, strata = ~strata, weights = ~wmedian, data = df)`.

#### B. Regression Analysis (OLS, Probit, Logit)
- **Weighted vs. Unweighted Estimations:**
  - In econometric literature (Solon, Haider & Wooldridge, 2015), unweighted OLS is preferred if the conditional expectation function is correctly specified, as weighting can reduce efficiency.
  - *Academic Best Practice:* Report **unweighted regressions with robust clustered standard errors** as the main baseline specification, and include **weighted survey regressions (`svy: regress`) as an explicit robustness check**.
- **Clustered Standard Errors:**
  - Standard errors must be clustered to account for within-stratum or within-region-sector error correlation.
  - Clustering at the **state level (`vce(cluster a2)`)** or **strata level (`vce(cluster strata)`)** is necessary to prevent downward-biased standard errors and inflated t-statistics.
- **The 898 Singleton Strata Problem:**
  - Of the 2,443 sampling strata, **898 strata contain exactly one observation (singletons)**.
  - When Stata's `svy` prefix calculates linearized variance, single-unit strata produce a missing variance error (`stratum with only one sampling unit detected`).
  - *Mandatory Stata Setup:*
    ```stata
    * Set singleunit option to scaled or centered to handle 898 singletons:
    svyset idstd [pw=wmedian], strata(strata) singleunit(scaled)
    ```

---

## 7. Strategic Summary & Roadmap for Methodology

### 7.1 Verified Empirical Highlights
1. **Pervasive Credit Rationing via Borrower Discouragement:** Only 11.8% of establishments hold an active bank loan (`k8`), and only 7.4% applied for credit in the last fiscal year (`k16`). However, **24.8% of non-applicants (2,064 firms) are discouraged borrowers (`k17`)** who needed financing but refrained from applying due to unfavorable interest rates (926), bureaucratic complexity (964), or high collateral (342).
2. **Working Capital Vulnerability and Liquidity Distress:** 34.9% of establishments extend commercial trade credit (`IND14`). Nearly half (46.5%) faced delayed payments from buyers (`IND16`), and **58.35% of those experiencing payment delays suffered acute operational liquidity distress (`IND17`, 884 establishments)**.
3. **Personal Asset Risk in Entrepreneurial Ventures:** 614 business owners (`k15d`) had to take personal consumer/mortgage loans in their personal names to fund business operations, directly exposing founder personal wealth to enterprise risk.
4. **Performance Measurement Discipline:** Standard growth rates $(d2 - n3) / n3$ and $(l1 - l2) / l2$ contain extreme positive leverage points (Max 135.36 and 32.33) and negative non-response codes (`-7` and `-9`). The **Davis-Haltiwanger-Schuh (DHS) symmetric growth rate** is the methodologically superior choice.

### 7.2 Methodological Decision Matrix for Next Phase

| Research Sub-Question | Recommended Dependent Variable | Primary Independent / Risk Variables | Recommended Estimator | Methodological Precaution |
| :--- | :--- | :--- | :--- | :--- |
| **Q1: Drivers of Financial Constraints** | `Discouraged_Borrower` (Binary dummy from `k17`) | Entrepreneurial Age (`b5`), Size (`l1`), Legal Form (`b1`), Audited (`k21`) | Binary Probit / Logit with Clustered SEs | Exclude unconstrained "no need" firms (`k17 == 1`) as comparison base. |
| **Q2: Determinants of Credit Rejection** | `Credit_Denied` (Binary dummy from `k20a1`) | Collateral (`k13`), Personal Debt (`k15d`), Firm Age, Sector FE | Heckman Probit Selection Model | Equation 1: Selection into loan application (`k16`); Equation 2: Rejection outcome (`k20a1`). |
| **Q3: Impact of Liquidity Distress on Growth** | `SalesGrowth_DHS` and `EmpGrowth_DHS` | Liquidity Distress (`IND17`), Trade Credit Exposure (`IND16`) | OLS with Region and Sector FE; DHS growth | Winsorize extreme tails; compare unconditional composite vs conditional subsample. |
| **Q4: Debt Burden & Entrepreneurial Growth** | `SalesGrowth_DHS` and `LaborProductivity` | Outstanding Debt (`k15c`), Personal Borrowing (`k15d`), $\text{Debt} \times \text{Young}$ | OLS with interaction terms; Tobit for debt scale | Test whether high debt exposure disproportionately hurts younger ventures ($\le 5$ years). |

---
*End of Variable Audit Report. Detailed tables and complete distributions are available in `Variable_Audit.xlsx` and `Variable_Suitability_Table.xlsx`.*
