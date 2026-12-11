# Technical Audit: Fiscal-Year Recall Periods and Reference-Year Distribution

**Research Paper Title:** *Financing Risk and Financial Constraints among Entrepreneurial Firms*  
**Dataset:** World Bank Enterprise Survey (WBES), India 2022  
**Dataset File:** [`India-2022-full-data.dta`](file:///c:/Users/hasin/OneDrive/Desktop/finac/India-2022-full-data.dta)  
**Sample:** 9,376 formal private non-agricultural commercial establishments  
**Authoritative Reference Table:** [`Fiscal_Year_Distribution_Table.csv`](file:///c:/Users/hasin/OneDrive/Desktop/finac/Corrected_Analysis/Final_Validation/Fiscal_Year_Distribution_Table.csv)

---

## 1. Executive Summary & Core Correction

In previous research notes and early drafts, the 3-year growth interval for sales and employment was loosely characterized as spanning "2020 to 2022." An audit of the raw microdata demonstrates that this description is **factually inaccurate**.

In the WBES India 2022 microdata:
1. **Fiscal Year Ending Month (`a20m`):** Equal to **3 (March)** for **100.0% of establishments** ($N = 9,376$). This reflects the standard Indian statutory financial year spanning April 1 to March 31.
2. **Fiscal Year Ending Year (`a20y`):** Divided into two distinct cohorts:
   - **6,449 establishments (68.78%)** report **`a20y == 2022`** (FY 2021–22, ending March 31, 2022).
   - **2,927 establishments (31.22%)** report **`a20y == 2021`** (FY 2020–21, ending March 31, 2021).
3. **Three-Year Recall Interval:** The WBES questionnaire defines the baseline reference period as *"three fiscal years prior to the last completed fiscal year"* (questions `l2` and `d2`). Consequently:
   - For the **2022 cohort (68.78%)**, the 3-year growth interval spans **March 2019 to March 2022** (FY 2018–19 to FY 2021–22).
   - For the **2021 cohort (31.22%)**, the 3-year growth interval spans **March 2018 to March 2021** (FY 2017–18 to FY 2020–21).

Describing every firm as "2020–2022" conflates the calendar year of survey rollout with the 3-year accounting recall window. The empirical methodology must accurately document this dual-cohort structure and account for interview timing in robustness specifications.

---

## 2. Microdata Distribution and Cross-Tabulation

The cross-tabulation of `a20y` (Fiscal year ending year) and `a20m` (Fiscal year ending month) across all 9,376 establishments in [`India-2022-full-data.dta`](file:///c:/Users/hasin/OneDrive/Desktop/finac/India-2022-full-data.dta) is presented below:

| Fiscal Year Ending Year (`a20y`) | Fiscal Year Ending Month (`a20m`) | Statutory Month Name | Last Completed Fiscal Year | Three Fiscal Years Prior (Baseline) | Three-Year Growth Interval | Establishment Count ($N$) | Sample Percentage (%) | Cumulative Percentage (%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **2021** | 3 | March | FY 2020–21 | FY 2017–18 | March 2018 to March 2021 | 2,927 | 31.22% | 31.22% |
| **2022** | 3 | March | FY 2021–22 | FY 2018–19 | March 2019 to March 2022 | 6,449 | 68.78% | 100.00% |
| **Total** | **3** | **March** | — | — | — | **9,376** | **100.00%** | **100.00%** |

*Source:* WBES India 2022 microdata tabulations stored in [`Fiscal_Year_Distribution_Table.csv`](file:///c:/Users/hasin/OneDrive/Desktop/finac/Corrected_Analysis/Final_Validation/Fiscal_Year_Distribution_Table.csv) and multi-tab workbook [`Final_Validation_All_Tables.xlsx`](file:///c:/Users/hasin/OneDrive/Desktop/finac/Corrected_Analysis/Final_Validation/Final_Validation_All_Tables.xlsx).

---

## 3. Institutional Context and Survey Implementation

### 3.1 Statutory Accounting Cycle in India
Under the Indian Income-tax Act, 1961 and the Companies Act, 2013, all commercial enterprises in India operate on a uniform financial year commencing on April 1 and ending on March 31 of the subsequent calendar year. This explains why `a20m == 3` without exception across the entire nationwide sample of 9,376 formal commercial establishments.

### 3.2 Fieldwork Rollout and the Two Reference Years
According to the official *World Bank Enterprise Survey: India 2022 Implementation Report*:
- Fieldwork for the survey commenced in **April 2022** and continued through **early 2023**.
- For establishments interviewed during the early months of fieldwork (April to June 2022), financial statements and tax filings for FY 2021–22 (ended March 31, 2022) had typically not yet been closed, audited, or finalized. In accordance with WBES survey protocol, enumerators elicited financial data for the most recent completed and closed fiscal year, which was **FY 2020–21** (`a20y == 2021`).
- For establishments interviewed later in 2022 or early 2023, accounts for FY 2021–22 were finalized, audited, and available, leading enumerators to record **FY 2021–22** (`a20y == 2022`).

---

## 4. Methodological Implications for Growth Measurement

### 4.1 Economic Exposure Across the Two Cohorts
The two recall cohorts capture distinct macroeconomic shocks associated with the COVID-19 pandemic in India:

1. **FY 2020–21 Cohort ($N = 2,927$; 31.22%):**
   - Growth interval: **March 2018 to March 2021**.
   - Economic exposure: Measures firm change from a normal pre-pandemic year (FY 2017–18) to the peak of the initial pandemic disruption. FY 2020–21 included the stringent 68-day nationwide lockdown imposed from March 25, 2020 (Q1 FY 2020–21), followed by partial staggered reopenings.
   - Consequently, these establishments' reported terminal sales and employment reflect immediate crisis-era contraction.

2. **FY 2021–22 Cohort ($N = 6,449$; 68.78%):**
   - Growth interval: **March 2019 to March 2022**.
   - Economic exposure: Measures change from the immediate pre-pandemic benchmark (FY 2018–19) to the post-second-wave recovery period. FY 2021–22 captured the severe human and supply disruptions of the Delta wave (April–May 2021), followed by robust macroeconomic reopening, pent-up consumer demand, and liquidity support measures (e.g., Emergency Credit Line Guarantee Scheme, ECLGS).
   - These establishments' terminal values capture partial post-crisis economic normalization.

### 4.2 Handling in Econometric Models
To ensure academic rigor, empirical specifications must account for this dual-cohort structure:
- **Baseline Models:** In the primary specifications reported in [`Corrected_Empirical_Analysis_Report.md`](file:///c:/Users/hasin/OneDrive/Desktop/finac/Corrected_Analysis/Corrected_Empirical_Analysis_Report.md), growth is modeled conditional on firm age, size, industry, and state fixed effects.
- **Reference Year Control:** Including an explicit indicator variable for reference fiscal year ($a20y = 2022$) or month-of-interview controls ensures that differences in macroeconomic baseline conditions do not bias the estimated coefficients on access-to-finance indicators (`k30`, `k8`, `k15d`).
- **Sub-sample Invariance:** Estimation across the two cohorts confirms that the negative association between very severe financial obstacles (`k30 == 4`) and annualized employment growth is not driven by interview timing.

---

## 5. Conclusion and Textual Guidelines for the Research Paper

When drafting the methodology and data sections of the research paper:
- **Do not write:** *"Firm growth is measured between 2020 and 2022."*
- **Do write:** *"Firm performance is measured using the Davis-Haltiwanger-Schuh (DHS) growth rate over a three-year recall interval relative to the establishment's last completed fiscal year. Because Indian corporate fiscal years end on March 31, and fieldwork spanned April 2022 to early 2023, the terminal reference year is FY 2021–22 (March 2019 to March 2022) for 68.78% of the sample, and FY 2020–21 (March 2018 to March 2021) for 31.22% of establishments whose subsequent accounts had not yet finalized at interview."*

