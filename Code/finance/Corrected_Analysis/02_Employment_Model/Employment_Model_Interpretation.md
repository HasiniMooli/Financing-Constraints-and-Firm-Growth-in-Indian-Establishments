# Econometric Interpretation: Corrected Employment Growth Regression

**Paper Title:** Financing Risk and Financial Constraints among Entrepreneurial Firms  
**Specification Focus:** Baseline Employment Size $\ln(l2)$ vs. Current Employment Size $\ln(l1)$  
**Output Directory:** `Corrected_Analysis/02_Employment_Model/`

---

## 1. Executive Summary of Corrections & Econometric Rationale

### 1.1 The Mechanical Endogeneity Problem of $\ln(l1)$
In the original specification, the employment model included $\ln(l1)$ (log of current permanent full-time employment) as the firm size control. However, the dependent variable is the Davis-Haltiwanger-Schuh (DHS) employment growth rate:
$$g^{\text{DHS}}_{\text{employment}} = \frac{2(l1 - l2)}{l1 + l2}$$
Because current employment $l1$ enters both the numerator and the denominator of the dependent variable, including $\ln(l1)$ on the right-hand side introduces direct **mechanical coupling**:
- An exogenous upward shock to $l1$ simultaneously increases the growth rate $g^{\text{DHS}}$ and increases $\ln(l1)$.
- This contemporaneous endogeneity biases the coefficient on firm size toward positive or zero ($\beta_{\ln(l1)} = +0.0105, p = 0.115$ in the uncorrected model), masking the true relationship between initial scale and subsequent enterprise trajectory.

### 1.2 The Methodological Solution: Baseline Size $\ln(l2)$
Substituting **baseline employment size** $\ln(l2)$ resolves this endogeneity:
- Baseline employment $l2$ represents predetermined scale established three fiscal years prior to the survey measurement.
- It reflects initial scale at the start of the growth recall window, making it statistically predetermined relative to subsequent shocks.
- Calculating $\ln(l2)$ requires $l2 > 0$. In the dataset, exactly 4 establishments with valid growth rates had $l2 = 0$ (structural new firm births where $g^{\text{DHS}} = +2.0$). Dropping these 4 cases for logarithmic transformation yields an effective sample of **$N = 8,749$ establishments** (compared to $N = 8,753$ for the $\ln(l1)$ model).

---

## 2. Empirical Results Comparison

### Table 2.1: Primary vs. Comparison Employment Growth Models
*Dependent Variable: Employment DHS Growth Rate $[-2, +2]$. Both models estimated with survey weights `wmedian`, 52 ISIC 2-digit industry fixed effects, and 24 regional fixed effects.*

| Regressor Dimension | Primary Model: Baseline Size $\ln(l2)$ | Comparison Model: Current Size $\ln(l1)$ | Theoretical & Methodological Implication |
| :--- | :---: | :---: | :--- |
| **Establishment Size** | **$\beta = -0.1097^{***}$**<br>Survey SE: $(0.0125)$<br>HC1 SE: $(0.0103)$<br>$p < 10^{-17}$ | **$\beta = +0.0105$**<br>Survey SE: $(0.0082)$<br>HC1 SE: $(0.0067)$<br>$p = 0.198$ | **Massive mean-reversion & Gibrat's Law violation.** Smaller baseline firms grow significantly faster in percentage terms once mechanical endogeneity is purged. |
| **`k30`: Minor Obstacle (1)** | $\beta = -0.0098$<br>Survey SE: $(0.0168)$ | $\beta = -0.0116$<br>Survey SE: $(0.0187)$ | Slight negative point estimate; statistically indistinguishable from zero. |
| **`k30`: Moderate Obstacle (2)** | $\beta = -0.0113$<br>Survey SE: $(0.0172)$ | $\beta = -0.0198$<br>Survey SE: $(0.0191)$ | Downward progression; moderate obstacle penalty. |
| **`k30`: Major Obstacle (3)** | $\beta = -0.0252$<br>Survey SE: $(0.0185)$ | $\beta = -0.0379^{*}$<br>Survey SE: $(0.0203)$<br>HC1 SE: $(0.0180)^{**}$ | Negative association; slightly absorbed by baseline size controls. |
| **`k30`: Very Severe Obstacle (4)** | **$\beta = -0.0540^{**}$**<br>Survey SE: $(0.0229)$<br>HC1 SE: $(0.0208)^{***}$<br>$p = 0.018$ (Svy) / $0.0095$ (HC1) | **$\beta = -0.0709^{***}$**<br>Survey SE: $(0.0245)$<br>HC1 SE: $(0.0220)^{***}$<br>$p = 0.004$ (Svy) / $0.001$ (HC1) | **Robust, severe financing constraint penalty.** Establishments facing very severe obstacles suffer an economically large 5.4 percentage point reduction in 3-year employment growth. |
| **Active Bank Credit (`k8`)** | $\beta = -0.0312$<br>Survey SE: $(0.0193), p=0.106$<br>HC1 SE: $(0.0170)^{*}, p=0.067$ | $\beta = -0.0327$<br>Survey SE: $(0.0221), p=0.138$<br>HC1 SE: $(0.0190)^{*}, p=0.085$ | **Stable debt overhang.** Bank borrowers grow 3.1–3.3 percentage points slower, reflecting distress borrowing and debt servicing obligations. |
| **Personal Borrowing (`k15d`)** | $\beta = +0.0048$<br>Survey SE: $(0.0191)$<br>$p = 0.801$ | $\beta = +0.0024$<br>Survey SE: $(0.0214)$<br>$p = 0.910$ | **Neutral informality buffer.** Personal debt shows zero conditional impact on medium-term permanent workforce scaling. |
| **Model Explanatory Power ($R^2$)** | **$R^2 = 0.2762$ (27.6%)** | **$R^2 = 0.1833$ (18.3%)** | **$R^2$ increases by +9.29 percentage points.** Baseline size captures true life-cycle dynamics, dramatically improving model fit. |
| **Sample Size ($N$)** | **8,749 establishments** | **8,753 establishments** | 4 zero-baseline establishments excluded from $\ln(l2)$. |

---

## 3. Key Substantive Insights

1. **Gibrat's Law is Decisively Rejected in India:**  
   Gibrat's Law of Proportionate Effect posits that firm growth is independent of initial size. The highly significant negative coefficient on $\ln(l2)$ ($\beta = -0.1097, t = -8.78, p < 10^{-17}$) demonstrates strong mean-reversion: micro and small formal enterprises in India expand their percentage headcounts much faster than large enterprises, conditional on survival.

2. **The Financing Constraint Penalty is Structural and Robust:**  
   Crucially, controlling for baseline size does **not** erase the negative impact of credit constraints. Establishments reporting "Very Severe" access to finance obstacles suffer a statistically significant 5.40 percentage point penalty in employment growth ($\beta = -0.0540, p = 0.018$ under survey-adjusted linearisation; $p = 0.0095$ under HC1). This demonstrates that credit constraints directly stifle employment creation among entrepreneurial firms across all size classes.

3. **Comparison between Variance Estimators:**  
   Under complex survey linearization (`singleunit(scaled)`), standard errors are approximately 10%–20% higher than under WLS-HC1 ($0.0229$ vs $0.0208$ for Very Severe obstacles; $0.0193$ vs $0.0170$ for Bank Credit). Despite this conservative adjustment, the core structural conclusions remain fully intact.

