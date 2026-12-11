* ==============================================================================
* STATA REPLICATION SCRIPT: Financing Risk and Financial Constraints
* Dataset: India-2022-full-data.dta (WBES India 2022)
* ==============================================================================

clear all
set more off
use "India-2022-full-data.dta", clear

* 1. Dependent Variables
replace d2 = . if d2 < 0
replace n3 = . if n3 < 0
gen sales_dhs = 2*(d2 - n3)/(d2 + n3) if (d2 >= 0 & n3 >= 0 & (d2 + n3) > 0)

replace l1 = . if l1 < 0
replace l2 = . if l2 < 0
gen emp_dhs = 2*(l1 - l2)/(l1 + l2) if (l1 >= 0 & l2 >= 0 & (l1 + l2) > 0)

* 2. Financing Variables
replace k30 = . if k30 < 0
gen bank_credit = .
replace bank_credit = 1 if k8 == 1
replace bank_credit = 0 if k8 == 2

gen personal_loan = .
replace personal_loan = 1 if k15d == 1
replace personal_loan = 0 if k15d == 2

* 3. Control Variables
replace b5 = . if b5 < 0
gen firm_age = a20y - b5
gen firm_age_sq = firm_age^2
gen log_l1 = ln(l1)
gen log_l2 = ln(l2) if l2 > 0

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
replace exporter = 1 if d3c > 0 & d3c <= 100
replace exporter = 0 if d3c == 0

gen isic2 = floor(d1a2_v4 / 100)

* 4. Survey Setup (Tentative with singleton scaling)
svyset [pw=wmedian], strata(strata) singleunit(scaled)

* 5. Main Regressions
* Model 1: Sales Growth
reg sales_dhs b0.k30 bank_credit personal_loan firm_age firm_age_sq log_l1 b3.b1 b3 owner_manager female_owner b7 female_manager quality_cert external_audit exporter i.isic2 i.a2 [pw=wmedian], vce(robust)

* Model 2: Employment Growth
reg emp_dhs b0.k30 bank_credit personal_loan firm_age firm_age_sq log_l1 b3.b1 b3 owner_manager female_owner b7 female_manager quality_cert external_audit exporter i.isic2 i.a2 [pw=wmedian], vce(robust)

* Model 2 Alternative: Baseline size log_l2
reg emp_dhs b0.k30 bank_credit personal_loan firm_age firm_age_sq log_l2 b3.b1 b3 owner_manager female_owner b7 female_manager quality_cert external_audit exporter i.isic2 i.a2 [pw=wmedian], vce(robust)
