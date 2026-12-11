* ==============================================================================
* STATA DO-FILE: Task 1 - Survey Design Verification and Declaration
* Dataset: India-2022-full-data.dta (WBES India 2022)
* ==============================================================================

clear all
set more off
capture log close
log using "stata_survey_design.log", replace text

use "India-2022-full-data.dta", clear

* 1. Audit Primary Sampling Unit (PSU) and Stratification
describe idstd strata wmedian wstrict wweak
count
codebook idstd, compact
codebook strata, compact

* Verify unique establishments
isid idstd

* Inspect sampling weights
summarize wmedian wstrict wweak, detail

* Inspect stratum distribution and singletons
preserve
contract strata, freq(count)
count if count == 1
count if count == 2
count if count >= 3
summarize count, detail
restore

* 2. Official WBES Complex Survey Design Declaration
* PSU: idstd (individual commercial establishment)
* Probability Weight: wmedian (median eligibility cross-sectional weight)
* Strata: strata (4-way design strata cross-classifying region, sector, size, panel)
* Singleunit adjustment: scaled (scales singleton variance by average multi-unit variance)

svyset idstd [pweight=wmedian], strata(strata) singleunit(scaled)
svydescribe

log close
