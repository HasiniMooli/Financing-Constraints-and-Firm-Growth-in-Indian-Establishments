import io
import sys

sys.stdout.reconfigure(encoding='utf-8')

blueprint_v2 = """# Empirical Research Methodology Blueprint (Version 2.0)

**Paper Title:**  
# **Financing Risk and Financial Constraints among Entrepreneurial Firms**

**Target Publication Standard:** Applied Empirical Corporate Finance / Entrepreneurship Economics  
**Dataset Reference:** World Bank Enterprise Survey (WBES), India 2022 (`India-2022-full-data.dta`)  
**Target Unit of Analysis:** Formal Private Non-Agricultural Commercial Establishments ($N = 9,376$)  
**Methodological Status:** Revised Empirical Blueprint (Incorporating Methodological Audit Pass 2)  
**Authoritative Input References:**
- `Corrected_Variable_Audit_Report.md`
- `Corrected_Data_Quality_Report.md`
- `Corrected_Variable_Suitability_Table.xlsx`

---

## 1. Research Framework and Conceptual Architecture

### 1.1 The Research Problem
Entrepreneurial firms in emerging economies operate in financially underdeveloped institutional environments characterized by severe information asymmetry, weak contract enforcement, and friction-laden credit markets. While a substantial literature analyzes formal bank credit rationing, entrepreneurial ventures rely heavily on fragmented financing channels—specifically personal borrowing by owners/managers for business activities and inter-firm trade credit.

In the Indian economy, where the vast majority of formal commercial enterprises operate as unincorporated entities (sole proprietorships and partnerships), firms encounter distinct financial constraints and operating risks:
1. **Financial Constraints:** Subjective obstacles to credit access, direct credit denial by formal lenders, and pervasive borrower discouragement deterring formal loan applications.
2. **Financing Risk and Operational Liquidity Friction:** Outstanding formal debt liabilities and operational cash-flow vulnerability arising from delayed customer receivables in supply chains.

The core research objective of this paper is to investigate how distinct dimensions of **financial constraints** (subjective obstacles, formal bank credit access, and borrower discouragement) and **financing risk / liquidity friction** (outstanding formal debt, personal borrowing for business activities, and liquidity problems caused by delayed customer payments) affect **establishment performance (sales growth) and workforce adjustments (employment growth)**.

---

### 1.2 Theoretical Foundation and Channel Transmission

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                                 THEORETICAL CHANNELS                                   │
└───────────────────────────────────────────┬────────────────────────────────────────────┘
                                            │
    ┌───────────────────────────────────────┼────────────────────────────────────────┐
    ▼                                       ▼                                        ▼
[CHANNEL 1: CREDIT CONSTRAINTS]    [CHANNEL 2: PERSONAL BORROWING] [CHANNEL 3: TRADE CREDIT]
Stiglitz-Weiss (1981) Credit        Berger-Udell (1998) Financing   Meltzer (1960); Petersen-Rajan
Rationing & Borrower               Intermingling; Personal Credit   (1997) Trade Credit Chain;
Discouragement (Kon-Storey 2003)    Used for Commercial Operations  Boissay-Gropp (2013) Liquidity
  │                                   │                             Contagion
  ├─ Suppresses capex & expansion     ├─ Personal loan for business ├─ Customer payment delays
  └─ Constrains working capital       └─ Distress financing vs gap     (receivables delinquency)
                                                                    └─ Realized liquidity problems
                                                                               │
    └───────────────────────────────────────┬──────────────────────────────────┘
                                            ▼
                           [FIRM PERFORMANCE DYNAMICS]
                             Revenue Growth (Sales DHS)
                           Workforce Expansion (Emp DHS)
```

1. **Credit Rationing and Borrower Discouragement (Stiglitz & Weiss, 1981; Kon & Storey, 2003):**  
   Information opacity prevents formal financial institutions from price-discriminating between viable and unviable projects, generating rationing on new applications (`k20a1`) and non-price contractual barriers (collateral demands, procedural complexity) that lead to **borrower discouragement** (`k17`). Discouraged firms forgo investment, constraining capacity and revenue growth.
2. **Personal Borrowing for Business Activities (Berger & Udell, 1998):**  
   When entrepreneurial ventures lack audited records or pledgeable assets, owners/managers frequently utilize personal loans to finance commercial operations (`k15d`). This borrowing reflects financial intermingling; while injecting immediate liquidity, it may indicate constrained corporate credit access or distress financing.
3. **Trade Credit Friction and Realized Liquidity Problems (Petersen & Rajan, 1997; Boissay & Gropp, 2013):**  
   Trade credit acts as a vital commercial financing mechanism. However, when customers delay payments beyond agreed terms (`IND16`), trade receivables become illiquid. For cash-constrained establishments, customer payment delays can precipitate **operational liquidity problems** (`IND17`), impairing working capital management and commercial operations.
4. **Outstanding Formal Debt Obligations (Myers, 1977; Bernanke et al., 1999):**  
   Outstanding bank debt (`k15c`) represents formal balance sheet liabilities. While credit finances tangible capital formation, existing debt balances impose fixed repayment obligations, heightening vulnerability during macroeconomic disruptions.

---

### 1.3 Research Objectives and Testable Hypotheses

- **Hypothesis 1 ($H_1$ — Financing Obstacles):**  
  *Establishments reporting severe subjective access-to-finance obstacles exhibit significantly lower sales and employment growth than unconstrained establishments.*
- **Hypothesis 2 ($H_2$ — Formal Credit Access):**  
  *Establishments holding active formal bank credit lines or loans achieve higher sales and employment growth than unbanked establishments.*
- **Hypothesis 3 ($H_3$ — Borrower Discouragement):**  
  *Among non-applicants, discouraged borrowers experience significantly lower growth than unconstrained non-borrowers that had sufficient internal capital.*
- **Hypothesis 4 ($H_4$ — Personal Borrowing for Business):**  
  *Establishments whose owners/managers use personal loans to finance business activities exhibit differential growth patterns, reflecting credit substitution or financial distress.*
- **Hypothesis 5 ($H_5$ — Liquidity Problems from Payment Delays):**  
  *Establishments whose delayed customer receivables cause realized liquidity problems experience significant revenue contraction and reduced workforce expansion.*

---

## 2. Variable Operationalization and Measurement

| Variable Name | Economic Concept | Exact WBES Variable / Construction Formula | Measurement Scale | Expected Sign ($\partial \text{Growth} / \partial X$) | Methodological Limitations & Data Realities |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`Sales_DHS_Growth`** | Revenue Dynamics (Primary Dependent Variable) | $g_{i,\text{Sales}}^{\text{DHS}} = \frac{2(d2_i - n3_i)}{d2_i + n3_i}$ | Continuous bounded $[-2, +2]$ | **Dependent Variable** | Nominal revenue; spans dual fiscal-year cohorts (`a20y` $\in \{2021, 2022\}$); preserves 3 zero baselines ($n3=0 \implies +2.0$); excludes 118 startups ($n3=-7$). |
| **`Emp_DHS_Growth`** | Workforce Dynamics (Alternative Dependent Variable) | $g_{i,\text{Emp}}^{\text{DHS}} = \frac{2(l1_i - l2_i)}{l1_i + l2_i}$ | Continuous bounded $[-2, +2]$ | **Dependent Variable** | Permanent full-time headcount; preserves 4 zero baselines ($l2=0 \implies +2.0$); excludes 121 startups ($l2=-7$); omits temporary/contract labor. |
| **`k30`** | Subjective Access to Finance Obstacle | Survey question `k30`: 0 = None, 1 = Minor, 2 = Moderate, 3 = Major, 4 = Very severe | Ordinal (0 to 4) or Binary Severe ($k30 \ge 3$) | Negative ($-$) | Subjective managerial perception; potential reporting optimism/pessimism. Valid $N = 9,348$ (excl. 18 not applicable, 10 DK). |
| **`k8`** | Formal Bank Credit Access | Survey question `k8`: 1 = Yes (1,093), 2 = No (8,169) | Binary indicator | Positive ($+$) | Measures debt presence, not loan adequacy or interest rate terms. Valid $N = 9,262$ (excl. 114 DK). |
| **`Discouraged_Borrower`** | Borrower Discouragement (Hidden Credit Constraint) | $1$ if $k16 == 2$ & $k17 \in \{2,3,4,5,6\}$ ($N=2,397$); $0$ if $k16 == 2$ & $k17 == 1$ ($N=5,386$) | Binary indicator | Negative ($-$) | Defined strictly among non-applicants ($N=7,783$); excludes 'Other' reasons ($k17=7, N=547$) and DK ($N=193$). Conditioned on non-application. |
| **`Credit_Denied`** | Direct Credit Rationing / Loan Rejection | $1$ if $k20a1 == 3$ ($N=55$); $0$ if $k20a1 \in \{1, 2\}$ ($N=492$) | Binary indicator | Negative ($-$) | Rare event ($N=55$ rejections out of 547 resolved applications); Heckman selection exploratory only; drops pending ($N=86$) and withdrawn ($N=25$). |
| **`k15d`** | Personal Borrowing for Business Activities | Survey question `k15d`: 1 = Yes (614), 2 = No (8,475) | Binary indicator | Ambiguous | Unconditional across all firms ($N=9,089$; excl. 287 DK). Captures personal loans used for business; does not identify loan source, terms, or legal recourse. |
| **`IND17` (Conditional)** | Liquidity Problems Caused by Delayed Receivables | Survey question `IND17`: 1 = Yes (884), 2 = No (631) | Binary indicator | Negative ($-$) | Restricted strictly to trade credit sellers facing payment delays ($N=1,515$; excl. 2 DK). Does not measure specific operational adjustments. |
| **`IND17_Composite` (Unconditional Sensitivity)** | Economy-Wide Delayed Payment Liquidity Problems | $1$ if $IND17 == 1$ ($N=884$); $0$ if $IND14 == 2$ ($6,083$), $IND16 == 2$ ($1,747$), or $IND17 == 2$ ($631$) | Binary indicator | Negative ($-$) | Unconditional sensitivity metric ($N=9,345$; excl. 29 DK on `IND14` and 2 DK on `IND17`). Conflates cash-only sellers with resilient credit sellers. |
| **`k15c`** | Outstanding Formal Debt Balance | Survey question `k15c`: Continuous INR debt balance | Continuous INR (log scale: $\ln(k15c)$) | Non-linear / Ambiguous | Available only for borrowers ($N=913$ valid: 26 zero balance, 887 positive); 109 missing borrower balances (80 refusals, 29 DKs) are strictly preserved as missing. |
| **`Firm_Age`** | Operational Firm Age | $\text{Age}_i = a20y_i - b5_i$ (using establishment fiscal year) | Continuous years (0 to 109) | Negative ($-$) / Non-linear | Operational age based on last completed fiscal year `a20y` (2021 or 2022); entered as linear and quadratic ($\text{Age}^2$). |
| **`Firm_Size`** | Firm Scale / Headcount | $\ln(l1_i) = \ln(\text{Permanent Full-Time Employees})$ | Continuous log headcount | Negative ($-$) / Positive ($+$) | Permanent employees only; excludes contract/temporary labor. Valid $N = 9,324$ (excl. 52 DK). |
| **`b1`** | Legal Status / Corporate Form | Categorical: Proprietorship (5,873), Partnership (1,405), Ltd Partnership (1,049), Traded (475), Non-traded (574) | Categorical dummies (Proprietorship base) | Positive ($+$) for corporate | 100% complete ($N=9,376$). Differentiates limited liability corporate entities from unincorporated firms. |
| **`b3a`** | Owner-Manager Identity | Survey question `b3a`: 1 = Largest owner is top manager (5,076), 2 = Professional manager (4,290) | Binary indicator | Ambiguous | Agency alignment vs managerial professionalization. Valid $N = 9,366$ (excl. 10 DK). |
| **`b3`** | Ownership Concentration | Survey question `b3`: % equity held by largest owner | Continuous % (1 to 100%) | Ambiguous | Captures blockholder control vs minority shareholder protection. Valid $N = 9,356$ (excl. 20 DK). |
| **`b4`** | Female Ownership Participation | Survey question `b4`: 1 = Any female owner exists (538), 2 = No (8,812) | Binary indicator | Ambiguous | Ownership participation dummy, not equity share. Valid $N = 9,350$ (excl. 26 DK). |
| **`b7`** | Managerial Sector Experience | Survey question `b7`: Years of sector experience of top manager | Continuous years (1 to 70) | Positive ($+$) | Industry tenure; does not measure formal university degree. Valid $N = 9,371$ (excl. 5 DK). |
| **`b7a`** | Female Executive Leadership | Survey question `b7a`: 1 = Top manager is female (670), 2 = Male (8,695) | Binary indicator | Ambiguous | Executive leadership gender dummy (7.15% prevalence). Valid $N = 9,365$ (excl. 11 DK). |
| **`b8`** | Quality Certification | Survey question `b8`: 1 = ISO/equivalent certified (2,497), 2 = No (6,804) | Binary indicator | Positive ($+$) | Operational and technological sophistication proxy. Valid $N = 9,301$ (excl. 5 in process, 70 DK). |
| **`k21`** | External Audit / Transparency | Survey question `k21`: 1 = Financial statements certified by external auditor (5,767), 2 = No (3,526) | Binary indicator | Positive ($+$) | Financial accounting transparency; reduces informational opacity. Valid $N = 9,293$ (excl. 83 DK). |
| **`d3c`** | Direct Export Participation | Survey question `d3c`: Direct exports as % of sales | Binary Exporter Dummy ($d3c > 0$) | Positive ($+$) | Direct international market engagement. Valid $N = 9,341$ (1,064 exporters, 8,277 non-exporters; excl. 35 DK). |
| **Industry FE** | Industry Fixed Effects | `a4a` (17 sampling sectors) or 2-digit ISIC Rev. 4 from `d1a2_v4` | Categorical fixed effects | N/A | Absorbs sector-specific technology, capital intensity, and sector inflation. |
| **Region FE** | Regional Fixed Effects | `a2`: 24 Sampling Regions / States | Categorical fixed effects | N/A | Absorbs regional GDP, legal institutions, and banking infrastructure. |

---

## 3. Econometric Model Specifications and Actual Complete-Case Sample Sizes

To avoid multicollinearity, mechanical correlation, and the conflation of distinct financing mechanisms, **separate regression models are specified for each financial constraint and risk channel**.

Every model includes the baseline control vector $\mathbf{X}_i$:
$$\mathbf{X}_i = \left\{ \text{Age}_i, \text{Age}_i^2, \ln(l1_i), \text{b1}_i, \text{b3}_i, \text{b3a}_i, \text{b4}_i, \text{b7}_i, \text{b7a}_i, \text{b8}_i, \text{k21}_i, \text{Exporter}_i \right\}$$
plus industry fixed effects ($\delta_{\text{sector}}$) and regional fixed effects ($\theta_{\text{region}}$).

### Summary Table of Actual Complete-Case Regression Sample Sizes

| Model Specification | Core Explanatory Variable | Dependent Variable | Full Conditioning / Subsample Definition | Raw Eligible $N$ | Complete-Case Regression $N$ |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Model 1** | Financing Obstacle (`k30`) | `Sales_DHS_Growth` | Unconditional across operating establishments | 9,233 | **9,018** |
| **Model 2** | Formal Bank Credit Access (`k8`) | `Sales_DHS_Growth` | Unconditional across operating establishments | 9,233 | **8,942** |
| **Model 3** | Borrower Discouragement (`k17`) | `Sales_DHS_Growth` | Restricted to non-applicants ($k16 == 2$) with clear reason | 7,783 | **7,552** |
| **Model 4** | Personal Borrowing (`k15d`) & Bank Debt (`k8`) | `Sales_DHS_Growth` | Unconditional across operating establishments | 9,089 | **8,771** |
| **Model 5A** | Liquidity Problems (`IND17`, Conditional) | `Sales_DHS_Growth` | Restricted to credit sellers facing delays ($IND14=1, IND16=1$) | 1,515 | **1,484** |
| **Model 5B** | Delayed Payment Composite (Unconditional) | `Sales_DHS_Growth` | Unconditional sensitivity composite across complete cases | 9,345 | **9,009** |
| **Model 6A** | Financing Obstacle (`k30`) | `Emp_DHS_Growth` | Unconditional across operating establishments | 9,205 | **9,020** |
| **Model 6B** | Formal Bank Credit Access (`k8`) | `Emp_DHS_Growth` | Unconditional across operating establishments | 9,205 | **8,944** |
| **Model 6C** | Borrower Discouragement (`k17`) | `Emp_DHS_Growth` | Restricted to non-applicants ($k16 == 2$) with clear reason | 7,783 | **7,552** |
| **Model 6D** | Personal Borrowing (`k15d`) & Bank Debt (`k8`) | `Emp_DHS_Growth` | Unconditional across operating establishments | 9,089 | **8,773** |
| **Model 6E** | Liquidity Problems (`IND17`, Conditional) | `Emp_DHS_Growth` | Restricted to credit sellers facing delays ($IND14=1, IND16=1$) | 1,515 | **1,484** |
| **Model 7 Part 1** | Borrowing Hurdle (Probit of `k8 == 1`) | Active Loan (`k8`) | Unconditional across establishments with valid credit status | 9,262 | **9,061** |
| **Model 7 Part 2** | Continuous Debt Balance ($\ln(k15c)$) | $\ln(\text{Debt Balance})$ | Restricted to active borrowers reporting positive debt ($k15c > 0$) | 887 | **864** |

---

### Detailed Model Descriptions

#### Model 1: Financial Constraints (`k30`) and Sales Growth
$$\text{Sales\_DHS\_Growth}_i = \alpha + \beta_1 \, \text{Fin\_Obstacle}_i + \mathbf{X}_i' \boldsymbol{\gamma} + \delta_{\text{sector}(i)} + \theta_{\text{region}(i)} + \varepsilon_i$$
- **Estimation Sample:** $N = 9,018$ complete cases.
- **Core Regressor:** $\text{Fin\_Obstacle}_i$:
  - *Specification 1A:* Binary severe constraint dummy ($1$ if $k30 \in \{3, 4\}$, $0$ otherwise).
  - *Specification 1B:* Indicator dummies for Minor ($k30=1$), Moderate ($k30=2$), Major ($k30=3$), and Very Severe ($k30=4$), with No Obstacle ($k30=0$) as the reference category.
  - *(Note: An ordered logit estimator cannot be applied here because the dependent variable is continuous sales growth).*

#### Model 2: Formal Bank Credit Access (`k8`) and Sales Growth
$$\text{Sales\_DHS\_Growth}_i = \alpha + \beta_2 \, \text{Bank\_Credit}_i + \mathbf{X}_i' \boldsymbol{\gamma} + \delta_{\text{sector}(i)} + \theta_{\text{region}(i)} + \varepsilon_i$$
- **Estimation Sample:** $N = 8,942$ complete cases.
- **Core Regressor:** $\text{Bank\_Credit}_i$ ($1$ if $k8 == 1$, $0$ if $k8 == 2$).
- **Caveat:** Estimates represent conditional associations; bank lending decisions are endogenous to unobserved firm creditworthiness.

#### Model 3: Borrower Discouragement and Sales Growth
$$\text{Sales\_DHS\_Growth}_i = \alpha + \beta_3 \, \text{Discouraged\_Borrower}_i + \mathbf{X}_i' \boldsymbol{\gamma} + \delta_{\text{sector}(i)} + \theta_{\text{region}(i)} + \varepsilon_i$$
- **Estimation Sample:** Restricted strictly to non-applicants ($k16 == 2$, $N = 7,552$ complete cases).
- **Core Regressor:** $\text{Discouraged\_Borrower}_i$ ($1$ if discouraged $k17 \in \{2,3,4,5,6\}$, $N = 2,333$; $0$ if unconstrained $k17 == 1$, $N = 5,219$).
- **Methodological Correction Regarding Selection:** Restricting the sample to non-applicants does **not** eliminate selection bias. The decision not to apply for a loan is non-random and reflects unobserved firm characteristics. The coefficient $\beta_3$ must be interpreted as the growth differential between discouraged and unconstrained firms *conditional on credit non-application*.

#### Model 4: Personal Borrowing for Business Activities (`k15d`) and Sales Growth
$$\text{Sales\_DHS\_Growth}_i = \alpha + \beta_4 \, \text{Personal\_Loan}_i + \beta_5 \, \text{Bank\_Credit}_i + \beta_6 \, (\text{Personal\_Loan}_i \times \text{Bank\_Credit}_i) + \mathbf{X}_i' \boldsymbol{\gamma} + \delta_s + \theta_r + \varepsilon_i$$
- **Estimation Sample:** $N = 8,771$ complete cases.
- **Core Regressors:** $\text{Personal\_Loan}_i$ ($1$ if $k15d == 1$, $0$ otherwise), $\text{Bank\_Credit}_i$ ($1$ if $k8 == 1$), and their interaction.
- **Interpretation:** Evaluates whether using personal loans for commercial activities is associated with growth penalties, and whether this relationship differs for banked vs. unbanked firms.

#### Model 5: Delayed Customer Receivables and Realized Liquidity Problems
- **Model 5A (Primary Conditional Model, $N = 1,484$ complete cases):**  
  $$\text{Sales\_DHS\_Growth}_i = \alpha + \beta_{5A} \, \text{Liquidity\_Problems}_i + \mathbf{X}_i' \boldsymbol{\gamma} + \delta_s + \theta_r + \varepsilon_i$$
  Restricted strictly to establishments that sell on credit and experienced delayed customer payments ($IND14=1, IND16=1$). Estimates the performance differential when payment delays cause liquidity problems ($IND17=1, N=868$ complete cases) versus when they do not ($IND17=2, N=616$ complete cases).
- **Model 5B (Unconditional Sensitivity Specification, $N = 9,009$ complete cases):**  
  $$\text{Sales\_DHS\_Growth}_i = \alpha + \beta_{5B} \, \text{IND17\_Composite}_i + \mathbf{X}_i' \boldsymbol{\gamma} + \delta_s + \theta_r + \varepsilon_i$$
  Treated strictly as a sensitivity check across the broader economy ($N = 868$ liquidity problems vs $N = 8,141$ non-distressed).

#### Model 6: Employment DHS Growth as an Alternative Real Outcome
$$\text{Emp\_DHS\_Growth}_i = \alpha + \beta \, \text{Financing\_Variable}_i + \mathbf{X}_i' \boldsymbol{\gamma} + \delta_s + \theta_r + \varepsilon_i$$
- **Estimation Samples:** Models 6A through 6E re-estimate Models 1 through 5A using `Emp_DHS_Growth` (Complete case $N$ ranges from 1,484 in 6E to 9,020 in 6A).

#### Model 7: Two-Part Model of Outstanding Formal Debt Balance (`k15c`)
$$\begin{aligned}
\text{Part 1 (Participation Hurdle):} \quad & \Pr(\text{Bank\_Credit}_i = 1 \mid \mathbf{Z}_i) = \Phi(\mathbf{Z}_i' \boldsymbol{\gamma}_1) \quad [N = 9,061 \text{ complete cases}] \\
\text{Part 2 (Continuous Debt Level):} \quad & \ln(\text{Debt\_Balance}_i) = \mathbf{W}_i' \boldsymbol{\gamma}_2 + u_i \quad \text{for } \text{Debt\_Balance}_i > 0 \quad [N = 864 \text{ complete cases}]
\end{aligned}$$
- **Preferred Over Tobit:** Tobit assumes that a single latent mechanism dictates both the probability of borrowing and the debt volume ($\boldsymbol{\gamma}_1 = \boldsymbol{\gamma}_2 / \sigma$). The Two-Part Model relaxes this restriction, allowing institutional access drivers (auditing `k21`, corporate form `b1`) to decouple from balance volume drivers (firm scale).
- **Treatment of Zero and Missing Balances:**
  - Among the 1,093 establishments with loans (`k8 == 1`), **26 establishments report exactly zero outstanding debt balance ($k15c == 0$)**, representing undrawn credit lines or repaid facilities. They are included in Part 1 ($k8=1$) but excluded from log-linear positive debt regressions in Part 2 ($N = 887$ positive balances, $N = 864$ complete cases).
  - The **109 missing borrower balances (80 refusals, 29 DKs) are strictly preserved as missing in Part 2 and are NEVER converted to zero**. Converting missing values to zero would falsely treat active, leveraged borrowers as debt-free.

---

## 4. Control Variable Evaluation and Selection

| Control Variable | Rationale for Inclusion | Functional Form | Evaluation of Redundancy and Collinearity |
| :--- | :--- | :--- | :--- |
| **Firm Age (`b5`, `a20y`)** | Controls for learning-by-doing, market reputation, and lifecycle dynamics. | Computed as $\text{Age}_i = a20y_i - b5_i$ using establishment fiscal year. Linear Age and Quadratic $\text{Age}^2$. | Centered to avoid collinearity. Accounts for dual fiscal-year cohorts. |
| **Firm Size (`l1`)** | Controls for scale economies, capital access, and Gibrat's Law. | Continuous $\ln(l1_i) = \ln(\text{Permanent Full-Time Employees})$. | Continuous $\ln(l1)$ is preferred. Categorical `a6a` is omitted in baseline models to avoid redundancy. |
| **Legal Status (`b1`)** | Differentiates corporate limited liability from unincorporated sole proprietorships. | 4 categorical dummies (Partnership, Ltd Partnership, Traded Co, Non-traded Co; Sole Proprietorship as base). | Non-redundant governance indicator; controls for legal liability structure. |
| **Ownership Concentration (`b3`)** | Proxies for internal corporate governance and owner-principal monitoring. | Continuous equity share of largest owner (1 to 100%). | Low correlation with other firm controls ($r < 0.15$). |
| **Owner-Manager Identity (`b3a`)** | Captures owner-manager agency alignment versus professional management. | Binary dummy ($1$ if largest owner is top manager, $0$ otherwise). | Non-redundant; interacts with governance and firm age. |
| **Female Ownership (`b4`)** | Controls for documented gender differences in commercial credit access. | Binary dummy ($1$ if any female owner exists, $0$ otherwise). | Distinct from top manager gender `b7a` ($r = 0.22$). |
| **Manager Experience (`b7`)** | Captures managerial human capital and industry networking. | Continuous years of top manager experience in the sector. | Distinct from quality certification `b8`. |
| **Female Top Manager (`b7a`)** | Controls for executive leadership gender differences. | Binary dummy ($1$ if top manager is female, $0$ otherwise). | Non-redundant; 7.15% sample prevalence. |
| **Quality Certification (`b8`)** | Proxies for operational and technological sophistication (ISO/equivalent). | Binary dummy ($1$ if certified, $0$ otherwise). | Distinct from manager experience; low collinearity with financial variables. |
| **External Audit (`k21`)** | Captures accounting transparency and mitigation of information opacity. | Binary dummy ($1$ if financial statements certified by external auditor, $0$ otherwise). | Not collateral; vital control for credit underwriting. |
| **Direct Exports (`d3c`)** | Controls for global market engagement and trade exposure. | Binary exporter dummy ($1$ if $d3c > 0$, $0$ otherwise). | Binary dummy preferred over zero-inflated continuous share (88.6% non-exporters). |
| **Industry Fixed Effects** | Absorbs sector-specific technology, capital intensity, and sector inflation. | 17 sampling sectors (`a4a`) or 2-digit ISIC Rev. 4 from `d1a2_v4`. | Essential fixed effects. |
| **Region Fixed Effects** | Controls for state GDP, local judicial efficiency, and banking infrastructure. | 24 state/region fixed effect dummies (`a2`). | Orthogonal to firm-level characteristics. |

*(Terminology Rule: The 5–99 employee group is referred to strictly as **WBES small and medium establishment-size groups**, not "Indian MSMEs", because Indian statutory MSME definitions under the MSMED Act 2020 are based on investment and turnover thresholds rather than headcount).*

---

## 5. Survey Design and Econometric Inference

### 5.1 Official Survey Design Documentation
The World Bank Enterprise Survey India 2022 Implementation Report documents a **stratified simple random sampling** design:
1. **Sampling Frame:** Derived from official administrative registers (Annual Survey of Industries for manufacturing; commercial registers and directories for services).
2. **Stratification Scheme:** Strata are constructed via a 4-way cross-classification:
   $$\text{Stratum} = \text{Sampling Region (`a2`, 24)} \times \text{Industry Sector (`a4a`, 17)} \times \text{Size Group (`a6a`, 4 or 8)} \times \text{Panel Status (`panel`, 2)}$$
   This granular stratification generates **2,443 strata** in the dataset.
3. **Sampling Weights:**
   - **`wmedian`:** Sampling weight based on median eligibility assumptions ($\sum = 1,928,953.62$; mean = 205.73; range = 1.0 to 2,806.32). This is the official WBES-recommended weight for cross-sectional population estimates.
   - **`wstrict`:** Weight based on strict eligibility assumptions ($\sum = 1,265,491.00$).
   - **`wweak`:** Weight based on weak eligibility assumptions ($\sum = 2,072,646.00$).
   - *(Note: `wstrong` does not exist in the dataset).*
4. **Primary Sampling Unit (PSU) and `idstd`:**
   - The sampling unit (PSU) is the **individual commercial establishment**.
   - `idstd` is the **globally unique standardized establishment identifier** ($N = 9,376$ unique values). It is NOT a cluster identifier in a multi-stage cluster sampling sense. Treating `idstd` as a cluster variable treats each establishment as a cluster of size 1.

---

### 5.2 The 898 Singleton Strata and Inference Methodologies

Out of 2,443 strata in `strata`, exactly **898 strata contain $n_h = 1$ (singletons)**.

#### Comparison of Inference Methods and Their Limitations

| Inference Method | Econometric Specification | Theoretical Justification | Methodological Limitations & Practical Concerns |
| :--- | :--- | :--- | :--- |
| **1. Complex Survey Design Variance Estimation (Stratified Model)** | Stata: `svyset [pw=wmedian], strata(strata) singleunit(scaled)` | Formally accounts for the survey design, stratified selection, and unequal sampling probabilities across the 2,443 strata. | Because 898 strata are singletons, standard linearization dividing by $n_h - 1 = 0$ fails. The `singleunit(scaled)` option scales variance using the sample average, which is an artificial adjustment. Sensitive to empty strata across sub-sample models. |
| **2. Regional Cluster-Robust Standard Errors** | Weighted Least Squares (`[pw=wmedian]`) with `vce(cluster a2)` (24 clusters) | Accounts for arbitrary intra-regional error correlation and local credit/labor market shocks across the 24 states. | Does not model the fine-grained 4-way stratification structure. With 24 state clusters, standard errors may be subject to few-cluster bias (Cameron & Miller, 2015 recommend $\ge 30\text{–}50$ clusters). |
| **3. Region-Sector Cluster-Robust Standard Errors** | Weighted Least Squares (`[pw=wmedian]`) with `vce(cluster a2_a4a)` ($N_{\text{clusters}} \approx 350$) | Clusters at the state-industry level, reflecting local industrial credit markets. Avoids few-cluster bias while adjusting for local error correlation. | Ad-hoc clustering choice; does not directly reflect the formal CAPI selection probabilities. |
| **4. Heteroskedasticity-Robust Standard Errors (Huber-White)** | Weighted Least Squares (`[pw=wmedian]`) with `vce(robust)` | Adjusts for arbitrary establishment-level heteroskedasticity in large samples ($N > 9,000$). | Ignores potential spatial correlation across establishments within the same state or district. |

**Recommended Strategy:** Report baseline models using Weighted Least Squares with weights `wmedian` and standard errors adjusted for the complex survey design via `singleunit(scaled)`. In robustness tables, present comparison specifications using region-clustered standard errors (`vce(cluster a2)`) and Huber-White robust standard errors (`vce(robust)`).

---

## 6. Industry Classification and Price Deflation Investigation

### 6.1 Industry Classification: Sampling-Frame vs. Realized Primary Activity
The WBES India 2022 documentation records industry classifications at multiple levels:
- **`a4a` (Sampling-Frame Industry Sector):** 17 broad sectors based on the original administrative listing frame from which establishments were sampled.
- **`a4b` (Industry Screener Sector):** 34 categories labeled with 2-digit codes used during screening.
- **`d1a2_v4` (Main Product/Service ISIC Rev. 4.0 Code):** Detailed 4-digit ISIC Revision 4.0 classification representing the establishment's realized main product or service generating the largest share of sales (`d1a3`).

**Distinction and Trade-Off:**
- Sampling-frame sectors (`a4a`) reflect the design strata, but establishments frequently experience product-mix shifts or listing inaccuracies (e.g., an establishment sampled under food manufacturing `15` actually generates the majority of revenue from retail `47` or catering `56`).
- Realized activity (`d1a2_v4`) accurately reflects the firm's true commercial operations.
- **Defensible Choice:** Baseline models will utilize 2-digit ISIC Rev. 4 fixed effects derived from realized primary activity (`d1a2_v4`), grouped at the division level ($\lfloor \text{d1a2\_v4} / 100 \rfloor$, yielding 52 active divisions). Sensitivity tables will verify that results are invariant to using the 17 sampling sectors (`a4a`).

---

### 6.2 Wholesale Price Index (WPI) Deflation and Nominal Growth
- **Verified Facts on Official WPI:**
  - The official Wholesale Price Index (Base Year 2011–12 = 100), released by the Office of the Economic Adviser, Ministry of Commerce and Industry, covers **Manufactured Products** classified under National Industrial Classification (NIC-2008). NIC-2008 is concorded with ISIC Revision 4 at the 2-digit division level (Divisions 10 through 33).
  - Official annual average index values for **WPI Manufactured Products**:
    * FY 2018–19 (April 2018 – March 2019): **117.9**
    * FY 2019–20 (April 2019 – March 2020): **118.3**
    * FY 2020–21 (April 2020 – March 2021): **123.4**
    * FY 2021–22 (April 2021 – March 2022): **136.5**
  - For establishments whose fiscal year closed in March 2022 (`a20y == 2022`), the 3-year increase in manufacturing WPI was $\frac{136.5 - 117.9}{117.9} = \mathbf{15.78\%}$.
  - For establishments whose fiscal year closed in March 2021 (`a20y == 2021`), the 3-year increase in manufacturing WPI was $\frac{123.4 - 113.8}{113.8} = \mathbf{8.44\%}$ (using FY 2017–18 index of 113.8).
- **The WPI Coverage Limitation:**
  - WPI covers **only physical goods**. It does **NOT cover commercial services** (Retail `47`, Wholesale `46`, Accommodation & Food `55–56`, Transportation `49–52`, IT Services `62–63`), which represent **42.2% of the WBES sample** ($N = 3,959$).
- **Methodological Clarification Regarding Fixed Effects:**
  - Including industry fixed effects does **NOT** convert nominal sales growth into real growth. Industry fixed effects absorb average sector-level growth trends and average price changes, demeaning the dependent variable within sectors. However, they do not convert nominal figures into constant-price units or account for within-sector firm-level price dispersion.
- **Empirical Strategy:**
  - *Baseline Specification:* Report nominal DHS sales growth with 2-digit sector fixed effects across the full sample ($N = 9,018$), explicitly acknowledging that growth is nominal.
  - *Manufacturing Robustness Check:* For manufacturing establishments ($N = 5,417$), construct real sales growth by deflating $d2$ and $n3$ using 2-digit WPI Manufactured Products series matched via an official NIC-2008 to ISIC Rev. 4 crosswalk, accounting for the establishment's specific fiscal-year close (`a20y`).

---

## 7. Identification Strategy and Endogeneity Boundaries

### 7.1 Boundaries on Causal Inference
Because the WBES India 2022 dataset is cross-sectional (longitudinal panel tracking across rounds is not integrated into this release), **causal relationships cannot be asserted without exogenous identification**. Estimates reflect conditional associations.

### 7.2 Methodological Evaluation of Potential Instruments
- **Peer / Leave-One-Out Average Borrowing:**
  - In preliminary discussions, using the leave-one-out region-sector average bank borrowing rate ($\bar{Z}_{(-i),sr}$) was considered as an instrument for formal credit access (`k8`).
  - **Correction Regarding the Exclusion Restriction:** Peer borrowing averages in the same region and sector reflect local credit supply, but also local economic demand, infrastructure quality, and regional agglomeration shocks. These factors directly influence an establishment's sales growth independently of its own borrowing status, violating the exclusion restriction.
  - **Decision:** Peer averages will **not** be presented as a valid instrumental variable. The baseline models will present conditional correlations, and an IV specification will only be pursued if an external administrative instrument (such as historical district-level bank branch expansion under the Lead Bank Scheme) can be credibly linked.
- **Heckman Selection Probit for Credit Denial (`k20a1`):**
  - With only 55 denial events out of 547 resolved applications (rare event), and without a verified exclusion restriction (a variable predicting loan application `k16` that is legitimately excluded from bank credit approval `k20a1`), the Heckman selection model is identified purely through functional form non-linearity. This generates severe collinearity between the inverse Mills ratio and first-stage regressors.
  - **Decision:** The Heckman model is designated as **exploratory only**. Baseline credit rationing models will estimate standard Probit with Firth penalized maximum likelihood on resolved applicants.

---

## 8. Robustness and Diagnostic Testing Strategy

1. **Alternative Performance Metrics:** Re-estimate Models 1–5 using permanent employment growth (`Emp_DHS_Growth`, $N = 9,205$), apparent labor productivity ($\ln(d2/l1)$, $N = 9,307$), and log difference growth ($\ln(d2) - \ln(n3)$ for continuously positive firms).
2. **Influential Observation Diagnostics:** Compute **Cook's Distance**, **DFITs**, and studentized residuals across all specifications; test 1% and 99% winsorization of DHS growth.
3. **Alternative Variable Definitions:** Contrast binary severe obstacle ($k30 \ge 3$) against individual category dummies; contrast conditional `IND17` ($N = 1,484$) against the unconditional composite ($N = 9,009$).
4. **Multicollinearity Checks:** Verify that Variance Inflation Factors (VIF) remain below 5.0 across all specifications.
5. **Establishment-Size Heterogeneity:** Split samples into Small (5–19 employees, $N = 3,361$), Medium (20–99 employees, $N = 3,024$), and Large (100+ employees, $N = 2,991$) using WBES establishment-size groups.
6. **Age Cohort Heterogeneity:** Split into Young Ventures ($\text{Age} \le 5$ years) vs Mature Establishments ($\text{Age} > 5$ years).
7. **Weighting Sensitivity:** Compare `wmedian` weighted results against unweighted OLS and strict eligibility weights (`wstrict`).
8. **Two-Part Debt Model Comparison:** Contrast Two-Part Model results against a left-censored Tobit model across the unconditional sample ($N = 9,082$).

---

## 9. Structure of the Empirical Academic Paper

```
Section 1: Introduction
  1.1 Research Problem and Policy Context
  1.2 Theoretical Transmission Channels (Credit Rationing, Personal Borrowing, Trade Credit)
  1.3 Core Findings and Contributions

Section 2: Institutional Background and Literature Review
  2.1 Commercial Credit Allocation and MSME Financing in India
  2.2 Real Effects of Credit Rationing and Borrower Discouragement
  2.3 Inter-Firm Trade Credit and Delayed Payment Liquidity Problems

Section 3: Research Design and Dataset
  3.1 The World Bank Enterprise Survey (WBES) India 2022
  3.2 Stratified Random Sampling and Sampling Weights (wmedian, wstrict, wweak)
  3.3 The 898 Singleton Strata and Variance Estimation Methodologies

Section 4: Variable Definitions and Operationalization
  4.1 Measuring Enterprise Performance: The Davis-Haltiwanger-Schuh (DHS) Growth Metric
  4.2 Conceptual Disentanglement of Financing Constraints vs Financing Risk
  4.3 Personal Borrowing for Business Activities and Delayed Customer Receivables
  4.4 Comprehensive Firm-Level Control Vector

Section 5: Descriptive Statistics and Non-Response Analysis
  5.1 Summary Statistics Across Key Theoretical Variables
  5.2 CAPI Skip Patterns, Filter Skips, and Sub-Sample Shrinkage
  5.3 Distributional Properties: DHS Growth vs Standard Percentage Growth

Section 6: Econometric Specifications and Estimation Strategy
  6.1 Model 1: Subjective Financial Obstacles and Sales Growth (N = 9,018)
  6.2 Model 2: Formal Bank Borrowing and Enterprise Growth (N = 8,942)
  6.3 Model 3: Borrower Discouragement Costs Among Non-Applicants (N = 7,552)
  6.4 Model 4: Personal Borrowing for Business Activities (N = 8,771)
  6.5 Model 5: Delayed Receivables Liquidity Problems (Conditional vs Unconditional)
  6.6 Model 6: Employment Expansion Dynamics
  6.7 Model 7: Two-Part Hurdle Model of Outstanding Formal Debt Balance

Section 7: Empirical Results and Hypothesis Testing
  7.1 Baseline Growth Regressions
  7.2 Establishment-Size Heterogeneity (Small, Medium, Large)
  7.3 Economic Magnitude of Estimated Coefficients

Section 8: Robustness and Diagnostic Tests
  8.1 Employment Growth and Labor Productivity Robustness
  8.2 Influential Observations, Leverage, and Winsorization
  8.3 Manufacturing Price Deflation via 2-Digit WPI Mapping

Section 9: Methodological Limitations and Caveats
  9.1 Cross-Sectional Identification Boundaries and Endogeneity
  9.2 Boundaries on Unmeasured Default, NPAs, and Contractual Interest Rates
  9.3 Recall Window and Dual Fiscal-Year Reporting (FY 2020-21 vs FY 2021-22)

Section 10: Conclusion and Policy Implications
  10.1 Summary of Empirical Findings
  10.2 Policy Implications for Commercial Lending and Delayed Receivables in India
```

---

## 10. Summary of Methodological Boundaries and Strict Data Integrity Rules

1. **No Causal Overreach:** Associations are designated as conditional correlations.
2. **No Loan Default Claims:** `k20a1` is strictly treated as credit rationing/denial, never loan default or non-performing assets.
3. **No Customer Default Claims:** `IND16` is strictly treated as customer payment delays, never customer default or bad debts.
4. **No Debt Imputation to Missing Borrowers:** The 109 missing borrower balances (80 refusals, 29 DKs) are strictly preserved as missing in continuous models and are never converted to zero.
5. **DHS Metric Retention:** Bounded DHS growth is retained as the primary outcome to eliminate extreme outlier leverage and accommodate zero baselines.
6. **Statutory Terminology Discipline:** Establishments with 5–99 employees are referred to as WBES small and medium size groups, not statutory Indian MSMEs.
"""

with open('research_audit/Empirical_Research_Methodology_Blueprint_v2.md', 'w', encoding='utf-8') as f:
    f.write(blueprint_v2)

with open('Empirical_Research_Methodology_Blueprint_v2.md', 'w', encoding='utf-8') as f:
    f.write(blueprint_v2)

print("Saved Empirical_Research_Methodology_Blueprint_v2.md successfully to research_audit/ and root.")

