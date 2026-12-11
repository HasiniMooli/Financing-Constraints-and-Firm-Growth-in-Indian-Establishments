"""
Standalone Python Script: Task 3 - Sales DHS Growth Regressions (Model A vs Model B)
Paper: Financing Risk and Financial Constraints among Entrepreneurial Firms
Dataset: India-2022-full-data.dta (WBES India 2022)
Output: Corrected_Analysis/03_Sales_Model/
"""

import os
import sys
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.api as sm

sys.stdout.reconfigure(encoding='utf-8')

# Load microdata
raw_df = pd.read_stata('India-2022-full-data.dta', convert_categoricals=False)
clean_df = raw_df.copy()

# 1. Outcome: Sales DHS Growth (preserves zero baselines at +2.0)
clean_df.loc[clean_df['d2'] < 0, 'd2'] = np.nan
clean_df.loc[clean_df['n3'] < 0, 'n3'] = np.nan
sales_valid = clean_df['d2'].notna() & clean_df['n3'].notna() & ((clean_df['d2'] + clean_df['n3']) > 0)
clean_df['sales_dhs'] = np.nan
clean_df.loc[sales_valid, 'sales_dhs'] = 2.0 * (clean_df.loc[sales_valid, 'd2'] - clean_df.loc[sales_valid, 'n3']) / (clean_df.loc[sales_valid, 'd2'] + clean_df.loc[sales_valid, 'n3'])

# 2. Size Controls
clean_df.loc[clean_df['l1'] < 0, 'l1'] = np.nan
clean_df.loc[clean_df['l2'] < 0, 'l2'] = np.nan
clean_df['log_l1'] = np.log(clean_df['l1'].replace(0, np.nan))
clean_df['log_l2'] = np.log(clean_df['l2'].replace(0, np.nan))

# 3. Financing Variables
clean_df.loc[clean_df['k30'] < 0, 'k30'] = np.nan
clean_df['bank_credit'] = np.where(clean_df['k8'] == 1, 1, np.where(clean_df['k8'] == 2, 0, np.nan))
clean_df['personal_loan'] = np.where(clean_df['k15d'] == 1, 1, np.where(clean_df['k15d'] == 2, 0, np.nan))

# 4. Controls
clean_df.loc[clean_df['b5'] < 0, 'b5'] = np.nan
clean_df['firm_age'] = clean_df['a20y'] - clean_df['b5']
clean_df['firm_age_sq'] = clean_df['firm_age'] ** 2
clean_df.loc[clean_df['b3'] < 0, 'b3'] = np.nan
clean_df['owner_manager'] = np.where(clean_df['b3a'] == 1, 1, np.where(clean_df['b3a'] == 2, 0, np.nan))
clean_df['female_owner'] = np.where(clean_df['b4'] == 1, 1, np.where(clean_df['b4'] == 2, 0, np.nan))
clean_df.loc[clean_df['b7'] < 0, 'b7'] = np.nan
clean_df['female_manager'] = np.where(clean_df['b7a'] == 1, 1, np.where(clean_df['b7a'] == 2, 0, np.nan))
clean_df['quality_cert'] = np.where(clean_df['b8'] == 1, 1, np.where(clean_df['b8'] == 2, 0, np.nan))
clean_df['external_audit'] = np.where(clean_df['k21'] == 1, 1, np.where(clean_df['k21'] == 2, 0, np.nan))
clean_df['exporter'] = np.where((clean_df['d3c'] > 0) & (clean_df['d3c'] <= 100), 1, np.where(clean_df['d3c'] == 0, 0, np.nan))
clean_df['isic2'] = np.floor(clean_df['d1a2_v4'] / 100).astype(int)

ctrls = ['k30', 'bank_credit', 'personal_loan', 'firm_age', 'firm_age_sq', 'b1', 'b3', 'owner_manager', 'female_owner', 'b7', 'female_manager', 'quality_cert', 'external_audit', 'exporter', 'isic2', 'a2', 'wmedian', 'strata']

# Full samples
sample_mA = clean_df.dropna(subset=['sales_dhs', 'log_l1'] + ctrls).reset_index(drop=True)
sample_mB = clean_df.dropna(subset=['sales_dhs', 'log_l2'] + ctrls).reset_index(drop=True)

# Common sample
sample_mComm = clean_df.dropna(subset=['sales_dhs', 'log_l1', 'log_l2'] + ctrls).reset_index(drop=True)

print(f"Sample N: Model A (ln(l1)) = {len(sample_mA)}, Model B (ln(l2)) = {len(sample_mB)}, Common Sample = {len(sample_mComm)}")

# Formulas
f_A = "sales_dhs ~ C(k30, Treatment(reference=0)) + bank_credit + personal_loan + firm_age + firm_age_sq + log_l1 + C(b1, Treatment(reference=3)) + b3 + owner_manager + female_owner + b7 + female_manager + quality_cert + external_audit + exporter + C(isic2) + C(a2)"
f_B = "sales_dhs ~ C(k30, Treatment(reference=0)) + bank_credit + personal_loan + firm_age + firm_age_sq + log_l2 + C(b1, Treatment(reference=3)) + b3 + owner_manager + female_owner + b7 + female_manager + quality_cert + external_audit + exporter + C(isic2) + C(a2)"

# Fit WLS models
fit_A = sm.WLS.from_formula(f_A, data=sample_mA, weights=sample_mA['wmedian']).fit(cov_type='HC1')
fit_B = sm.WLS.from_formula(f_B, data=sample_mB, weights=sample_mB['wmedian']).fit(cov_type='HC1')

# Fit Common Sample models
fit_A_comm = sm.WLS.from_formula(f_A, data=sample_mComm, weights=sample_mComm['wmedian']).fit(cov_type='HC1')
fit_B_comm = sm.WLS.from_formula(f_B, data=sample_mComm, weights=sample_mComm['wmedian']).fit(cov_type='HC1')

print("Task 3 Estimation Finished.")
print(f"Full Sample: Model A R2 = {fit_A.rsquared:.4f} | Model B R2 = {fit_B.rsquared:.4f}")
print(f"Common Sample: Model A R2 = {fit_A_comm.rsquared:.4f} | Model B R2 = {fit_B_comm.rsquared:.4f}")

