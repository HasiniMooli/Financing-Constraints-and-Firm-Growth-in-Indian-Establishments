# Empirical Testing of the Monotonicity Hypothesis: Access to Finance Obstacle (`k30`)

**Research Paper Title:** *Financing Risk and Financial Constraints among Entrepreneurial Firms*  
**Dataset:** World Bank Enterprise Survey (WBES), India 2022  
**Dataset File:** [`India-2022-full-data.dta`](file:///c:/Users/hasin/OneDrive/Desktop/finac/India-2022-full-data.dta)  
**Authoritative Reference Table:** [`k30_Trend_and_Monotonicity_Tests_Table.csv`](file:///c:/Users/hasin/OneDrive/Desktop/finac/Corrected_Analysis/Final_Validation/k30_Trend_and_Monotonicity_Tests_Table.csv)  
**Master Workbook:** [`Final_Validation_All_Tables.xlsx`](file:///c:/Users/hasin/OneDrive/Desktop/finac/Corrected_Analysis/Final_Validation/Final_Validation_All_Tables.xlsx)

---

## 1. Executive Summary & Methodological Framing

A common intuition in enterprise studies is that perceived financial obstacles exert a strictly monotonic, progressively worsening penalty on firm performance: as obstacles increase from "No Obstacle" to "Minor", "Moderate", "Major", and "Very Severe", firm growth should decline in a statistically separable step-wise fashion.

Earlier working notes asserted a "strictly monotonic penalty" across `k30` categories. However, in rigorous academic econometrics, **a claim of strict step-wise monotonicity cannot be made on the basis of visual inspection of point estimates alone; it requires formal statistical hypothesis testing**.

This report presents formal econometrics tests of the `k30` obstacle hierarchy on both 3-year annualized Davis-Haltiwanger-Schuh (DHS) employment growth and DHS sales growth. The empirical results establish:
1. **Statistically Significant Linear Trend:** When modeled as an ordered linear trend (0 to 4), perceived obstacle severity exhibits a statistically significant negative slope on annualized employment growth ($\beta_{\text{trend}} = -0.00934, p = 0.0320$) and on annualized sales growth ($\beta_{\text{trend}} = -0.01091, p = 0.0480$).
2. **Extreme Category Contrast:** The penalty associated with a "Very Severe Obstacle" relative to "No Obstacle" is statistically significant in the primary employment model ($\beta = -0.0540, p = 0.0095$ under HC1 robust SE; $p = 0.0181$ under complex survey design SE).
3. **Absence of Step-Wise Separability:** Formal Wald tests of adjacent contrasts (Moderate vs. Minor, Major vs. Moderate, Very Severe vs. Major) demonstrate that **adjacent incremental steps are not statistically distinguishable from zero** ($p$-values range from $0.1948$ to $0.9551$).
4. **Methodological Conclusion:** Perceived financial obstacles do **not** exhibit a statistically established step-wise monotonic penalty. Rather, the empirical penalty is concentrated at the acute extremity of financial constraint ("Very Severe Obstacle"), while intermediate obstacle levels (Minor, Moderate, Major) represent a statistically indistinguishable plateau.

---

## 2. Statistical Framework & Formal Hypotheses

Let the regression specification for DHS growth ($g_i$) be:
$$g_i = \alpha + \sum_{k=1}^{4} \beta_k \cdot \mathbb{I}(k30_i = k) + \mathbf{X}_i \boldsymbol{\gamma} + \varepsilon_i$$
where $k30_i = 0$ ("No Obstacle") is the omitted reference category, $k=1$ is "Minor", $k=2$ is "Moderate", $k=3$ is "Major", and $k=4$ is "Very Severe".

To rigorously evaluate the structure of $\beta_1, \beta_2, \beta_3, \beta_4$, we implement three complementary formal tests:

### Test 1: Joint Significance of Obstacle Categories
$$H_0^{(1)}: \beta_1 = \beta_2 = \beta_3 = \beta_4 = 0 \quad \text{vs.} \quad H_1^{(1)}: \text{At least one } \beta_k \neq 0$$
Evaluated via a 4-degree-of-freedom Wald $\chi^2$ test.

### Test 2: Ordered Linear Trend
We replace the four categorical indicators with a single ordered linear variable $\text{Trend}_i \in \{0, 1, 2, 3, 4\}$:
$$g_i = \alpha + \beta_{\text{trend}} \cdot \text{Trend}_i + \mathbf{X}_i \boldsymbol{\gamma} + \varepsilon_i$$
$$H_0^{(2)}: \beta_{\text{trend}} = 0 \quad \text{vs.} \quad H_1^{(2)}: \beta_{\text{trend}} < 0$$
Evaluated via a two-sided $t$-test / Wald test.

### Test 3: Adjacent Contrast Monotonicity Tests
Strict step-wise monotonicity requires that each step increase in obstacle severity produces an incremental decline in growth:
- **Step 1 to 2 (Moderate vs. Minor):** $H_0^{(3a)}: \beta_2 - \beta_1 = 0$
- **Step 2 to 3 (Major vs. Moderate):** $H_0^{(3b)}: \beta_3 - \beta_2 = 0$
- **Step 3 to 4 (Very Severe vs. Major):** $H_0^{(3c)}: \beta_4 - \beta_3 = 0$
Evaluated via 1-degree-of-freedom linear hypothesis Wald tests: $\chi^2(1) = (\mathbf{R}\hat{\boldsymbol{\beta}})' [\mathbf{R} \hat{\mathbf{V}} \mathbf{R}']^{-1} (\mathbf{R}\hat{\boldsymbol{\beta}})$.

---

## 3. Empirical Results: Employment Growth Model

All models are estimated on the verified primary employment growth estimation sample ($N = 8,749$ establishments with complete baseline controls and positive baseline employment $l2 > 0$), controlling for baseline log employment ($\ln(l2)$), firm age, owner-manager status, female ownership, external audit status, direct exporter status, active bank credit, personal loans for business, state fixed effects, and 42 two-digit ISIC Rev. 4 industry fixed effects, weighted by sampling weight `wmedian`.

### Table 1: Point Estimates and Confidence Intervals across Obstacle Levels
| Obstacle Level (`k30`) | Point Estimate ($\hat{\beta}$) | Survey SE | HC1 Robust SE | 95% Confidence Interval (HC1) | $p$-value (Survey) | $p$-value (HC1) | Statistical Significance |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **0. No Obstacle (Ref)** | — | — | — | — | — | — | Reference Category ($N = 2,525$) |
| **1. Minor Obstacle** | $-0.0098$ | $0.0118$ | $0.0105$ | $[-0.0304, +0.0107]$ | $0.4074$ | $0.3478$ | Not Significant |
| **2. Moderate Obstacle** | $-0.0113$ | $0.0119$ | $0.0104$ | $[-0.0317, +0.0090]$ | $0.3421$ | $0.2755$ | Not Significant |
| **3. Major Obstacle** | $-0.0252$ | $0.0135$ | $0.0138$ | $[-0.0522, +0.0019]$ | $0.0620$ | $0.0681$ | Marginally Significant ($p < 0.10$) |
| **4. Very Severe Obstacle** | $-0.0540$ | $0.0229$ | $0.0208$ | $[-0.0948, -0.0132]$ | $0.0181$ | $0.0095$ | **Statistically Significant ($p < 0.01$)** |

### Table 2: Formal Hypothesis Tests on Employment Growth
| Test Description | Null Hypothesis ($H_0$) | Test Statistic | Degrees of Freedom | $p$-value | Statistical Conclusion |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Joint Significance** | $\beta_1 = \beta_2 = \beta_3 = \beta_4 = 0$ | Wald $\chi^2 = 7.276$ | 4 | $0.1220$ | Marginally significant jointly ($p = 0.122$). Reject only at 15% level. |
| **Ordered Linear Trend** | $\beta_{\text{trend}} = 0$ | $\hat{\beta}_{\text{trend}} = -0.00934$ | 1 | $0.0320$ (HC1)<br>$0.0618$ (Svy) | **Reject $H_0$ at 5% level (HC1)**. Statistically significant negative linear trend. |
| **Adjacent Step: Moderate vs. Minor** | $\beta_2 - \beta_1 = 0$ | $\Delta = -0.0015$<br>$\chi^2 = 0.010$ | 1 | $0.9185$ | **Fail to reject $H_0$**. Step difference is statistically indistinguishable from zero. |
| **Adjacent Step: Major vs. Moderate** | $\beta_3 - \beta_2 = 0$ | $\Delta = -0.0139$<br>$\chi^2 = 0.649$ | 1 | $0.4206$ | **Fail to reject $H_0$**. Step difference is statistically indistinguishable from zero. |
| **Adjacent Step: Very Severe vs. Major** | $\beta_4 - \beta_3 = 0$ | $\Delta = -0.0288$<br>$\chi^2 = 1.681$ | 1 | $0.1948$ | **Fail to reject $H_0$**. Step difference is statistically indistinguishable from zero. |

---

## 4. Empirical Results: Sales Growth Model

All models are estimated on the verified sales growth estimation sample ($N = 8,742$ establishments with complete sales and baseline size data), controlling for firm age, owner-manager status, female ownership, external audit status, direct exporter status, active bank credit, personal loans for business, state fixed effects, and 42 two-digit ISIC Rev. 4 industry fixed effects, weighted by sampling weight `wmedian`.

### Table 3: Point Estimates and Confidence Intervals across Obstacle Levels
| Obstacle Level (`k30`) | Point Estimate ($\hat{\beta}$) | Survey SE | HC1 Robust SE | 95% Confidence Interval (HC1) | $p$-value (Survey) | $p$-value (HC1) | Statistical Significance |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **0. No Obstacle (Ref)** | — | — | — | — | — | — | Reference Category ($N = 2,522$) |
| **1. Minor Obstacle** | $-0.0118$ | $0.0210$ | $0.0173$ | $[-0.0456, +0.0220]$ | $0.5750$ | $0.4943$ | Not Significant |
| **2. Moderate Obstacle** | $-0.0259$ | $0.0205$ | $0.0173$ | $[-0.0599, +0.0081]$ | $0.2057$ | $0.1349$ | Not Significant |
| **3. Major Obstacle** | $-0.0271$ | $0.0232$ | $0.0193$ | $[-0.0648, +0.0106]$ | $0.2425$ | $0.1593$ | Not Significant |
| **4. Very Severe Obstacle** | $-0.0464$ | $0.0414$ | $0.0346$ | $[-0.1143, +0.0215]$ | $0.2618$ | $0.1806$ | Not Significant |

### Table 4: Formal Hypothesis Tests on Sales Growth
| Test Description | Null Hypothesis ($H_0$) | Test Statistic | Degrees of Freedom | $p$-value | Statistical Conclusion |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Joint Significance** | $\beta_1 = \beta_2 = \beta_3 = \beta_4 = 0$ | Wald $\chi^2 = 4.022$ | 4 | $0.4030$ | **Fail to reject $H_0$**. Obstacle categories are not jointly significant ($p = 0.403$). |
| **Ordered Linear Trend** | $\beta_{\text{trend}} = 0$ | $\hat{\beta}_{\text{trend}} = -0.01091$ | 1 | $0.0480$ (HC1)<br>$0.0836$ (Svy) | **Reject $H_0$ at 5% level (HC1)**. Statistically significant negative linear trend. |
| **Adjacent Step: Moderate vs. Minor** | $\beta_2 - \beta_1 = 0$ | $\Delta = -0.0142$<br>$\chi^2 = 0.495$ | 1 | $0.4815$ | **Fail to reject $H_0$**. Step difference is statistically indistinguishable from zero. |
| **Adjacent Step: Major vs. Moderate** | $\beta_3 - \beta_2 = 0$ | $\Delta = -0.0013$<br>$\chi^2 = 0.003$ | 1 | $0.9551$ | **Fail to reject $H_0$**. Step difference is statistically indistinguishable from zero. |
| **Adjacent Step: Very Severe vs. Major** | $\beta_4 - \beta_3 = 0$ | $\Delta = -0.0192$<br>$\chi^2 = 0.327$ | 1 | $0.5677$ | **Fail to reject $H_0$**. Step difference is statistically indistinguishable from zero. |

---

## 5. Substantive Discussion and Methodological Takeaways

### 5.1 What the Statistical Tests Establish
1. **Evidence of an Overall Negative Trend:** For both employment and sales DHS growth, constraining the five ordinal tiers of `k30` to an ordered linear trend yields a negative, statistically significant slope at the 5% level ($\beta_{\text{trend}} \approx -0.009$ to $-0.011, p < 0.05$). This confirms that establishments reporting higher obstacle tiers, on average, expand at lower annualized rates.
2. **Acute Asymmetry at the Extremity:** In the employment model, the gap between "No Obstacle" and "Very Severe Obstacle" is economically large ($-5.40$ percentage points per year) and statistically significant at the 1% level ($p = 0.0095$ under HC1; $p = 0.0181$ under survey design). Severe credit bottlenecks correlate with measurable labor stagnation.

### 5.2 What the Statistical Tests Refute
1. **No Proof of Step-Wise Monotonicity:** While the point estimates visually decline in magnitude ($-0.0098 \rightarrow -0.0113 \rightarrow -0.0252 \rightarrow -0.0540$ in employment; $-0.0118 \rightarrow -0.0259 \rightarrow -0.0271 \rightarrow -0.0464$ in sales), the hypothesis that $\beta_{k} < \beta_{k-1}$ is not statistically supported. The Wald test between Minor and Moderate ($p = 0.9185$), Moderate and Major ($p = 0.4206$), and Major and Very Severe ($p = 0.1948$) fail to reject equality.
2. **The "Threshold / Non-Linear" Nature of Financial Obstacles:** These results indicate that subjective obstacle perceptions behave like a threshold phenomenon rather than a smooth step function. Low-to-moderate obstacles reflect routine frictions of doing business in an emerging market that managers navigate without observable growth deficits. Only when financing constraints reach an acute, binding crisis level ("Very Severe") do they translate into statistically observable growth divergence.

---

## 6. Textual Guidance for the Final Paper

When writing the empirical results section of the paper:
- **Incorrect Claim:** *"The results establish a strictly monotonic relationship, where each increasing tier of financial constraint causes an additional statistically significant decline in firm performance."*
- **Accurate Academic Statement:** *"Although the point estimates on subjective financial obstacles become progressively more negative as obstacle severity rises—consistent with a statistically significant ordered linear trend ($\beta_{\text{trend}} = -0.0093, p = 0.032$)—formal Wald tests of adjacent contrasts reveal that intermediate categories (minor, moderate, major) are not individually distinguishable from one another. Rather, the observable employment growth deficit is concentrated at the acute extremity: establishments reporting very severe obstacles experience an annualized DHS employment growth rate $5.40$ percentage points lower ($p = 0.0095$) than establishments reporting no obstacle."*

