* ==============================================================================
* STATA DO-FILE: Task 3 - Sales DHS Growth Regressions (Model A vs Model B)
* Dataset: India-2022-full-data.dta (WBES India 2022)
* ==============================================================================

clear all
set more off
capture log close
log using "stata_sales_models.log", replace text

use "India-2022-full-data.dta", clear

* 1. Outcome: Sales DHS Growth (preserves zero baselines at +2.0)
replace d2 = . if d2 < 0
replace n3 = . if n3 < 0
gen sales_dhs = 2*(d2 - n3)/(d2 + n3) if (d2 >= 0 & n3 >= 0 & (d2 + n3) > 0)

* 2. Size Controls: Current ln(l1) vs Baseline ln(l2)
replace l1 = . if l1 < 0
replace l2 = . if l2 < 0
gen log_l1 = ln(l1) if l1 > 0
gen log_l2 = ln(l2) if l2 > 0

* 3. Financing Variables
replace k30 = . if k30 < 0
gen bank_credit = .
replace bank_credit = 1 if k8 == 1
replace bank_credit = 0 if k8 == 2

gen personal_loan = .
replace personal_loan = 1 if k15d == 1
replace personal_loan = 0 if k15d == 2

* 4. Control Variables
replace b5 = . if b5 < 0
gen firm_age = a20y - b5
gen firm_age_sq = firm_age^2

replace b3 = . if b3 < 0
gen owner_manager = .
replace owner_manager = 1 if b3a == 1
replace owner_manager = 0 if b3a == 2

gen female_owner = .
replace female_owner = 1 if b4 == 1
replace female_owner = 0 if b4 == 2

replace b7 = . if b7 < 0
gen female_manager = .
replace female_manager = 1 if b7a == 1
replace female_manager = 0 if b7a == 2

gen quality_cert = .
replace quality_cert = 1 if b8 == 1
replace quality_cert = 0 if b8 == 2

gen external_audit = .
replace external_audit = 1 if k21 == 1
replace external_audit = 0 if k21 == 2

gen exporter = .
replace exporter = 1 if (d3c > 0 & d3c <= 100)
replace exporter = 0 if d3c == 0

gen isic2 = floor(d1a2_v4 / 100)

* 5. Declare Complex Survey Design
svyset idstd [pweight=wmedian], strata(strata) singleunit(scaled)

* 6. Sales Model A: Current Size ln(l1)
* A. Survey-Design Adjusted:
svy: regress sales_dhs ib0.k30 bank_credit personal_loan log_l1 firm_age firm_age_sq ib3.b1 b3 owner_manager female_owner b7 female_manager quality_cert external_audit exporter i.isic2 i.a2

* B. Weighted Least Squares with Robust HC1 Standard Errors:
regress sales_dhs ib0.k30 bank_credit personal_loan log_l1 firm_age firm_age_sq ib3.b1 b3 owner_manager female_owner b7 female_manager quality_cert external_audit exporter i.isic2 i.a2 [pweight=wmedian], vce(robust)

* 7. Sales Model B: Baseline Size ln(l2)
* A. Survey-Design Adjusted:
svy: regress sales_dhs ib0.k30 bank_credit personal_loan log_l2 firm_age firm_age_sq ib3.b1 b3 owner_manager female_owner b7 female_manager quality_cert external_audit exporter i.isic2 i.a2

* B. Weighted Least Squares with Robust HC1 Standard Errors:
regress sales_dhs ib0.k30 bank_credit personal_loan log_l2 firm_age firm_age_sq ib3.b1 b3 owner_manager female_owner b7 female_manager quality_cert external_audit exporter i.isic2 i.a2 [pweight=wmedian], vce(robust)

* 8. Common Sample Comparison (where both log_l1 and log_l2 are non-missing)
gen byte common_sample = (!missing(sales_dhs) & !missing(log_l1) & !missing(log_l2) & !missing(k30) & !missing(bank_credit) & !missing(personal_loan) & !missing(firm_age) & !missing(b1) & !missing(b3) & !missing(owner_manager) & !missing(female_owner) & !missing(b7) & !missing(female_manager) & !missing(quality_cert) & !missing(external_audit) & !missing(exporter))

* Sales Model A on Common Sample:
svy, subpop(common_sample): regress sales_dhs ib0.k30 bank_credit personal_loan log_l1 firm_age firm_age_sq ib3.b1 b3 owner_manager female_owner b7 female_manager quality_cert external_audit exporter i.isic2 i.a2

* Sales Model B on Common Sample:
svy, subpop(common_sample): regress sales_dhs ib0.k30 bank_credit personal_loan log_l2 firm_age firm_age_sq ib3.b1 b3 owner_manager female_owner b7 female_manager quality_cert external_audit exporter i.isic2 i.a2

log close
