"""
Standalone Python Script: Task 2 - Corrected Employment DHS Growth Regressions
Paper: Financing Risk and Financial Constraints among Entrepreneurial Firms
Dataset: India-2022-full-data.dta (WBES India 2022)
Output: Corrected_Analysis/02_Employment_Model/
"""

import os
import sys
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.api as sm
from patsy import dmatrices

sys.stdout.reconfigure(encoding='utf-8')

# Load microdata
raw_df = pd.read_stata('India-2022-full-data.dta', convert_categoricals=False)
clean_df = raw_df.copy()

# 1. Outcome: Employment DHS Growth (preserves zero baselines at +2.0)
clean_df.loc[clean_df['l1'] < 0, 'l1'] = np.nan
clean_df.loc[clean_df['l2'] < 0, 'l2'] = np.nan
emp_valid = clean_df['l1'].notna() & clean_df['l2'].notna() & ((clean_df['l1'] + clean_df['l2']) > 0)
clean_df['emp_dhs'] = np.nan
clean_df.loc[emp_valid, 'emp_dhs'] = 2.0 * (clean_df.loc[emp_valid, 'l1'] - clean_df.loc[emp_valid, 'l2']) / (clean_df.loc[emp_valid, 'l1'] + clean_df.loc[emp_valid, 'l2'])

# 2. Size Controls
clean_df['log_l2'] = np.log(clean_df['l2'].replace(0, np.nan))
clean_df['log_l1'] = np.log(clean_df['l1'].replace(0, np.nan))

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

# Complete case samples
sample_l2 = clean_df.dropna(subset=['emp_dhs', 'log_l2'] + ctrls).reset_index(drop=True)
sample_l1 = clean_df.dropna(subset=['emp_dhs', 'log_l1'] + ctrls).reset_index(drop=True)

print(f"Sample N: Primary Baseline ln(l2) = {len(sample_l2)}, Comparison Current ln(l1) = {len(sample_l1)}")

# Formulas
f_l2 = "emp_dhs ~ C(k30, Treatment(reference=0)) + bank_credit + personal_loan + firm_age + firm_age_sq + log_l2 + C(b1, Treatment(reference=3)) + b3 + owner_manager + female_owner + b7 + female_manager + quality_cert + external_audit + exporter + C(isic2) + C(a2)"
f_l1 = "emp_dhs ~ C(k30, Treatment(reference=0)) + bank_credit + personal_loan + firm_age + firm_age_sq + log_l1 + C(b1, Treatment(reference=3)) + b3 + owner_manager + female_owner + b7 + female_manager + quality_cert + external_audit + exporter + C(isic2) + C(a2)"

# Fit WLS models
fit_l2_hc1 = sm.WLS.from_formula(f_l2, data=sample_l2, weights=sample_l2['wmedian']).fit(cov_type='HC1')
fit_l1_hc1 = sm.WLS.from_formula(f_l1, data=sample_l1, weights=sample_l1['wmedian']).fit(cov_type='HC1')

print("Task 2 Estimation Finished.")
print(f"Primary Model R2 = {fit_l2_hc1.rsquared:.4f} | Comparison Model R2 = {fit_l1_hc1.rsquared:.4f}")

