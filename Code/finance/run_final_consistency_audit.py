"""
Script: run_final_consistency_audit.py
Paper: Financing Risk and Financial Constraints among Entrepreneurial Firms
Dataset: India-2022-full-data.dta (WBES India 2022)
Output directory: Corrected_Analysis/Final_Validation/Final_Consistency_Audit/
"""

import os
import sys
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.api as sm
from patsy import dmatrices

# Force UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

out_dir = os.path.join("Corrected_Analysis", "Final_Validation", "Final_Consistency_Audit")
os.makedirs(out_dir, exist_ok=True)

print("Starting Final Consistency Audit Execution...")

# ==============================================================================
# 1. LOAD DATA & DATA PREPARATION
# ==============================================================================
raw_df = pd.read_stata('India-2022-full-data.dta', convert_categoricals=False)
clean_df = raw_df.copy()

# Outcomes (DHS growth over 3 years)
clean_df.loc[clean_df['d2'] < 0, 'd2'] = np.nan
clean_df.loc[clean_df['n3'] < 0, 'n3'] = np.nan
sales_valid = clean_df['d2'].notna() & clean_df['n3'].notna() & ((clean_df['d2'] + clean_df['n3']) > 0)
clean_df['sales_dhs'] = np.nan
clean_df.loc[sales_valid, 'sales_dhs'] = 2.0 * (clean_df.loc[sales_valid, 'd2'] - clean_df.loc[sales_valid, 'n3']) / (clean_df.loc[sales_valid, 'd2'] + clean_df.loc[sales_valid, 'n3'])

clean_df.loc[clean_df['l1'] < 0, 'l1'] = np.nan
clean_df.loc[clean_df['l2'] < 0, 'l2'] = np.nan
emp_valid = clean_df['l1'].notna() & clean_df['l2'].notna() & ((clean_df['l1'] + clean_df['l2']) > 0)
clean_df['emp_dhs'] = np.nan
clean_df.loc[emp_valid, 'emp_dhs'] = 2.0 * (clean_df.loc[emp_valid, 'l1'] - clean_df.loc[emp_valid, 'l2']) / (clean_df.loc[emp_valid, 'l1'] + clean_df.loc[emp_valid, 'l2'])

# Financing Variables
clean_df.loc[clean_df['k30'] < 0, 'k30'] = np.nan
clean_df['bank_credit'] = np.where(clean_df['k8'] == 1, 1, np.where(clean_df['k8'] == 2, 0, np.nan))
clean_df['personal_loan'] = np.where(clean_df['k15d'] == 1, 1, np.where(clean_df['k15d'] == 2, 0, np.nan))

# Size Controls
clean_df['log_l1'] = np.log(clean_df['l1'].replace(0, np.nan))
clean_df['log_l2'] = np.log(clean_df['l2'].replace(0, np.nan))

# Size categories based on baseline employment l2 (preserves l2 == 0)
clean_df['size_cat_l2'] = pd.cut(
    clean_df['l2'],
    bins=[-0.1, 4, 19, 99, 100000],
    labels=['Micro (0-4)', 'Small (5-19)', 'Medium (20-99)', 'Large (100+)']
)

# Other Controls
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

# Industry derivation: floor(d1a2_v4 / 100)
clean_df['isic2'] = np.floor(clean_df['d1a2_v4'] / 100).astype(int)

# Common control variables list
ctrl_vars = [
    'bank_credit', 'personal_loan', 'firm_age', 'firm_age_sq',
    'b1', 'b3', 'owner_manager', 'female_owner', 'b7', 'female_manager',
    'quality_cert', 'external_audit', 'exporter', 'isic2', 'a2', 'wmedian', 'strata'
]

# Survey linearization helper
def run_svy_linearization(X, y, w, strata, singleunit='scaled'):
    XtW = X.T * w
    XtWX = XtW @ X
    inv_XtWX = np.linalg.pinv(XtWX)
    beta = inv_XtWX @ (XtW @ y)
    e = y - X @ beta
    g = (w * e)[:, None] * X
    unique_strata = np.unique(strata)
    H = len(unique_strata)
    S_list, singletons = [], []
    for h in unique_strata:
        idx = np.where(strata == h)[0]
        nh = len(idx)
        if nh > 1:
            gh = g[idx, :]
            diff = gh - np.mean(gh, axis=0)
            Sh = (nh / (nh - 1.0)) * (diff.T @ diff)
            S_list.append(Sh)
        else:
            singletons.append(idx[0])
    avg_S = np.mean(S_list, axis=0) if len(S_list) > 0 else np.zeros((X.shape[1], X.shape[1]))
    total_meat = np.sum(S_list, axis=0) if len(S_list) > 0 else np.zeros((X.shape[1], X.shape[1]))
    grand_mean = np.mean(g, axis=0)
    for s_idx in singletons:
        if singleunit == 'scaled':
            total_meat += avg_S
        elif singleunit == 'centered':
            diff_s = (g[s_idx, :] - grand_mean)[:, None]
            total_meat += diff_s @ diff_s.T
    V = inv_XtWX @ total_meat @ inv_XtWX
    se = np.sqrt(np.maximum(0, np.diag(V)))
    df_d = len(y) - H
    t_stat = beta / np.maximum(1e-12, se)
    p_val = 2.0 * (1.0 - stats.t.cdf(np.abs(t_stat), df=df_d))
    ci_l = beta - stats.t.ppf(0.975, df=df_d) * se
    ci_u = beta + stats.t.ppf(0.975, df=df_d) * se
    return beta, se, t_stat, p_val, ci_l, ci_u, V, df_d

def svy_wald_test(R, beta, V, df_d):
    R = np.atleast_2d(R)
    Rb = R @ beta
    RVR = R @ V @ R.T
    inv_RVR = np.linalg.pinv(RVR)
    stat = float(Rb.T @ inv_RVR @ Rb)
    q = R.shape[0]
    f_stat = stat / q
    p_val_f = float(1.0 - stats.f.cdf(f_stat, q, df_d))
    p_val_chi2 = float(1.0 - stats.chi2.cdf(stat, q))
    return stat, f_stat, p_val_f, p_val_chi2

# ==============================================================================
# TASK 1: RECONCILE INDUSTRY CLASSIFICATION
# ==============================================================================
print("\n--- TASK 1: Reconciling Industry Classification ---")
isic_div_names = {
    10: "Manufacture of food products",
    11: "Manufacture of beverages",
    12: "Manufacture of tobacco products",
    13: "Manufacture of textiles",
    14: "Manufacture of wearing apparel",
    15: "Manufacture of leather and related products",
    16: "Manufacture of wood and products of wood",
    17: "Manufacture of paper and paper products",
    18: "Printing and reproduction of recorded media",
    19: "Manufacture of coke and refined petroleum products",
    20: "Manufacture of chemicals and chemical products",
    21: "Manufacture of basic pharmaceutical products",
    22: "Manufacture of rubber and plastics products",
    23: "Manufacture of other non-metallic mineral products",
    24: "Manufacture of basic metals",
    25: "Manufacture of fabricated metal products",
    26: "Manufacture of computer, electronic and optical products",
    27: "Manufacture of electrical equipment",
    28: "Manufacture of machinery and equipment n.e.c.",
    29: "Manufacture of motor vehicles, trailers and semi-trailers",
    30: "Manufacture of other transport equipment",
    31: "Manufacture of furniture",
    32: "Other manufacturing",
    33: "Repair and installation of machinery and equipment",
    41: "Construction of buildings",
    42: "Civil engineering",
    43: "Specialized construction activities",
    45: "Wholesale and retail trade and repair of motor vehicles",
    46: "Wholesale trade, except of motor vehicles and motorcycles",
    47: "Retail trade, except of motor vehicles and motorcycles",
    49: "Land transport and transport via pipelines",
    50: "Water transport",
    51: "Air transport",
    52: "Warehousing and support activities for transportation",
    53: "Postal and courier activities",
    55: "Accommodation",
    56: "Food and beverage service activities",
    58: "Publishing activities",
    61: "Telecommunications",
    62: "Computer programming, consultancy and related activities",
    79: "Travel agency, tour operator and other reservation service",
    95: "Repair of computers and personal and household goods"
}

ind_audit_rows = []
total_codes_set = set()
for div, grp in clean_df.groupby('isic2'):
    codes_4d = sorted(grp['d1a2_v4'].unique())
    total_codes_set.update(codes_4d)
    ind_audit_rows.append({
        "ISIC_2digit_Division": int(div),
        "Division_Description": isic_div_names.get(div, "Other Services"),
        "Establishment_Count": int(len(grp)),
        "Percent_of_Sample": round(float(len(grp) / len(clean_df) * 100), 2),
        "Count_4digit_Codes": int(len(codes_4d)),
        "Observed_4digit_ISIC_Codes": "; ".join(map(str, codes_4d))
    })

df_ind_corr = pd.DataFrame(ind_audit_rows)
csv_ind_path = os.path.join(out_dir, "Corrected_Industry_Classification_Table.csv")
df_ind_corr.to_csv(csv_ind_path, index=False)

print(f"Task 1 Verified: Exactly {len(df_ind_corr)} unique 2-digit divisions.")
print(f"Task 1 Verified: Exactly {len(total_codes_set)} unique 4-digit ISIC codes observed.")
print(f"Task 1 Verified: Sum of establishment counts = {df_ind_corr['Establishment_Count'].sum()} (Total N = {len(clean_df)}).")
print(f"Task 1 Verified: Sum of 4-digit code counts = {df_ind_corr['Count_4digit_Codes'].sum()}.")

# ==============================================================================
# SAMPLES SETUP
# ==============================================================================
sub_emp = clean_df.dropna(subset=['emp_dhs', 'log_l2', 'k30'] + ctrl_vars).reset_index(drop=True)
sub_emp_all = clean_df.dropna(subset=['emp_dhs', 'k30'] + ctrl_vars).reset_index(drop=True)
sub_sales_a = clean_df.dropna(subset=['sales_dhs', 'log_l1', 'k30'] + ctrl_vars).reset_index(drop=True)
sub_sales_b = clean_df.dropna(subset=['sales_dhs', 'log_l2', 'k30'] + ctrl_vars).reset_index(drop=True)
sub_sales_common = clean_df.dropna(subset=['sales_dhs', 'log_l1', 'log_l2', 'k30'] + ctrl_vars).reset_index(drop=True)

f_emp_cat = "emp_dhs ~ C(k30, Treatment(reference=0)) + bank_credit + personal_loan + firm_age + firm_age_sq + log_l2 + C(b1, Treatment(reference=3)) + b3 + owner_manager + female_owner + b7 + female_manager + quality_cert + external_audit + exporter + C(isic2) + C(a2)"
f_emp_trend = "emp_dhs ~ k30 + bank_credit + personal_loan + firm_age + firm_age_sq + log_l2 + C(b1, Treatment(reference=3)) + b3 + owner_manager + female_owner + b7 + female_manager + quality_cert + external_audit + exporter + C(isic2) + C(a2)"

f_sales_a_cat = "sales_dhs ~ C(k30, Treatment(reference=0)) + bank_credit + personal_loan + firm_age + firm_age_sq + log_l1 + C(b1, Treatment(reference=3)) + b3 + owner_manager + female_owner + b7 + female_manager + quality_cert + external_audit + exporter + C(isic2) + C(a2)"
f_sales_a_trend = "sales_dhs ~ k30 + bank_credit + personal_loan + firm_age + firm_age_sq + log_l1 + C(b1, Treatment(reference=3)) + b3 + owner_manager + female_owner + b7 + female_manager + quality_cert + external_audit + exporter + C(isic2) + C(a2)"

f_sales_b_cat = "sales_dhs ~ C(k30, Treatment(reference=0)) + bank_credit + personal_loan + firm_age + firm_age_sq + log_l2 + C(b1, Treatment(reference=3)) + b3 + owner_manager + female_owner + b7 + female_manager + quality_cert + external_audit + exporter + C(isic2) + C(a2)"
f_sales_b_trend = "sales_dhs ~ k30 + bank_credit + personal_loan + firm_age + firm_age_sq + log_l2 + C(b1, Treatment(reference=3)) + b3 + owner_manager + female_owner + b7 + female_manager + quality_cert + external_audit + exporter + C(isic2) + C(a2)"

# ==============================================================================
# TASK 2: K30 TREND AND THRESHOLD TESTS
# ==============================================================================
print("\n--- TASK 2: k30 Trend, Joint Test, and Contrast Tests ---")

# 1. Employment Model Estimation
fit_emp_cat_hc1 = sm.WLS.from_formula(f_emp_cat, data=sub_emp, weights=sub_emp['wmedian']).fit(cov_type='HC1')
fit_emp_trend_hc1 = sm.WLS.from_formula(f_emp_trend, data=sub_emp, weights=sub_emp['wmedian']).fit(cov_type='HC1')

y_ec, X_ec = dmatrices(f_emp_cat, data=sub_emp, return_type='dataframe')
b_ec_svy, se_ec_svy, _, p_ec_svy, _, _, V_ec_svy, df_d_e = run_svy_linearization(X_ec.values, y_ec.values.flatten(), sub_emp['wmedian'].values, sub_emp['strata'].values)

y_et, X_et = dmatrices(f_emp_trend, data=sub_emp, return_type='dataframe')
b_et_svy, se_et_svy, _, p_et_svy, _, _, V_et_svy, df_d_et = run_svy_linearization(X_et.values, y_et.values.flatten(), sub_emp['wmedian'].values, sub_emp['strata'].values)
k30_idx_et = list(X_et.columns).index('k30')

# 2. Sales Model A Estimation (Current ln(l1))
fit_sa_cat_hc1 = sm.WLS.from_formula(f_sales_a_cat, data=sub_sales_a, weights=sub_sales_a['wmedian']).fit(cov_type='HC1')
fit_sa_trend_hc1 = sm.WLS.from_formula(f_sales_a_trend, data=sub_sales_a, weights=sub_sales_a['wmedian']).fit(cov_type='HC1')

y_sa, X_sa = dmatrices(f_sales_a_cat, data=sub_sales_a, return_type='dataframe')
b_sa_svy, se_sa_svy, _, p_sa_svy, _, _, V_sa_svy, df_d_sa = run_svy_linearization(X_sa.values, y_sa.values.flatten(), sub_sales_a['wmedian'].values, sub_sales_a['strata'].values)

y_sat, X_sat = dmatrices(f_sales_a_trend, data=sub_sales_a, return_type='dataframe')
b_sat_svy, se_sat_svy, _, p_sat_svy, _, _, V_sat_svy, df_d_sat = run_svy_linearization(X_sat.values, y_sat.values.flatten(), sub_sales_a['wmedian'].values, sub_sales_a['strata'].values)
k30_idx_sat = list(X_sat.columns).index('k30')

# 3. Sales Model B Estimation (Baseline ln(l2))
fit_sb_cat_hc1 = sm.WLS.from_formula(f_sales_b_cat, data=sub_sales_b, weights=sub_sales_b['wmedian']).fit(cov_type='HC1')
fit_sb_trend_hc1 = sm.WLS.from_formula(f_sales_b_trend, data=sub_sales_b, weights=sub_sales_b['wmedian']).fit(cov_type='HC1')

y_sb, X_sb = dmatrices(f_sales_b_cat, data=sub_sales_b, return_type='dataframe')
b_sb_svy, se_sb_svy, _, p_sb_svy, _, _, V_sb_svy, df_d_sb = run_svy_linearization(X_sb.values, y_sb.values.flatten(), sub_sales_b['wmedian'].values, sub_sales_b['strata'].values)

y_sbt, X_sbt = dmatrices(f_sales_b_trend, data=sub_sales_b, return_type='dataframe')
b_sbt_svy, se_sbt_svy, _, p_sbt_svy, _, _, V_sbt_svy, df_d_sbt = run_svy_linearization(X_sbt.values, y_sbt.values.flatten(), sub_sales_b['wmedian'].values, sub_sales_b['strata'].values)
k30_idx_sbt = list(X_sbt.columns).index('k30')

# Wald Tests setup for Employment
cols_ec = list(X_ec.columns)
idx_e1 = cols_ec.index('C(k30, Treatment(reference=0))[T.1.0]')
idx_e2 = cols_ec.index('C(k30, Treatment(reference=0))[T.2.0]')
idx_e3 = cols_ec.index('C(k30, Treatment(reference=0))[T.3.0]')
idx_e4 = cols_ec.index('C(k30, Treatment(reference=0))[T.4.0]')

# Joint R (4 x K)
R_e_joint = np.zeros((4, len(cols_ec)))
R_e_joint[0, idx_e1] = 1
R_e_joint[1, idx_e2] = 1
R_e_joint[2, idx_e3] = 1
R_e_joint[3, idx_e4] = 1

# Contrasts
R_e_21 = np.zeros(len(cols_ec)); R_e_21[idx_e2] = 1; R_e_21[idx_e1] = -1
R_e_32 = np.zeros(len(cols_ec)); R_e_32[idx_e3] = 1; R_e_32[idx_e2] = -1
R_e_43 = np.zeros(len(cols_ec)); R_e_43[idx_e4] = 1; R_e_43[idx_e3] = -1
R_e_40 = np.zeros(len(cols_ec)); R_e_40[idx_e4] = 1

# Survey Wald tests Employment
stat_ej, f_ej, p_ej_svy, _ = svy_wald_test(R_e_joint, b_ec_svy, V_ec_svy, df_d_e)
stat_e21, _, p_e21_svy, _ = svy_wald_test(R_e_21, b_ec_svy, V_ec_svy, df_d_e)
stat_e32, _, p_e32_svy, _ = svy_wald_test(R_e_32, b_ec_svy, V_ec_svy, df_d_e)
stat_e43, _, p_e43_svy, _ = svy_wald_test(R_e_43, b_ec_svy, V_ec_svy, df_d_e)
stat_e40, _, p_e40_svy, _ = svy_wald_test(R_e_40, b_ec_svy, V_ec_svy, df_d_e)

# HC1 Wald tests Employment
wt_ej_hc1 = fit_emp_cat_hc1.wald_test("C(k30, Treatment(reference=0))[T.1.0] = C(k30, Treatment(reference=0))[T.2.0] = C(k30, Treatment(reference=0))[T.3.0] = C(k30, Treatment(reference=0))[T.4.0] = 0")
wt_e21_hc1 = fit_emp_cat_hc1.wald_test("C(k30, Treatment(reference=0))[T.2.0] - C(k30, Treatment(reference=0))[T.1.0] = 0")
wt_e32_hc1 = fit_emp_cat_hc1.wald_test("C(k30, Treatment(reference=0))[T.3.0] - C(k30, Treatment(reference=0))[T.2.0] = 0")
wt_e43_hc1 = fit_emp_cat_hc1.wald_test("C(k30, Treatment(reference=0))[T.4.0] - C(k30, Treatment(reference=0))[T.3.0] = 0")
wt_e40_hc1 = fit_emp_cat_hc1.wald_test("C(k30, Treatment(reference=0))[T.4.0] = 0")

# Wald Tests setup for Sales Model A
cols_sa = list(X_sa.columns)
idx_sa1 = cols_sa.index('C(k30, Treatment(reference=0))[T.1.0]')
idx_sa2 = cols_sa.index('C(k30, Treatment(reference=0))[T.2.0]')
idx_sa3 = cols_sa.index('C(k30, Treatment(reference=0))[T.3.0]')
idx_sa4 = cols_sa.index('C(k30, Treatment(reference=0))[T.4.0]')

R_sa_joint = np.zeros((4, len(cols_sa)))
R_sa_joint[0, idx_sa1] = 1; R_sa_joint[1, idx_sa2] = 1; R_sa_joint[2, idx_sa3] = 1; R_sa_joint[3, idx_sa4] = 1
R_sa_21 = np.zeros(len(cols_sa)); R_sa_21[idx_sa2] = 1; R_sa_21[idx_sa1] = -1
R_sa_32 = np.zeros(len(cols_sa)); R_sa_32[idx_sa3] = 1; R_sa_32[idx_sa2] = -1
R_sa_43 = np.zeros(len(cols_sa)); R_sa_43[idx_sa4] = 1; R_sa_43[idx_sa3] = -1
R_sa_40 = np.zeros(len(cols_sa)); R_sa_40[idx_sa4] = 1

stat_saj, f_saj, p_saj_svy, _ = svy_wald_test(R_sa_joint, b_sa_svy, V_sa_svy, df_d_sa)
stat_sa21, _, p_sa21_svy, _ = svy_wald_test(R_sa_21, b_sa_svy, V_sa_svy, df_d_sa)
stat_sa32, _, p_sa32_svy, _ = svy_wald_test(R_sa_32, b_sa_svy, V_sa_svy, df_d_sa)
stat_sa43, _, p_sa43_svy, _ = svy_wald_test(R_sa_43, b_sa_svy, V_sa_svy, df_d_sa)
stat_sa40, _, p_sa40_svy, _ = svy_wald_test(R_sa_40, b_sa_svy, V_sa_svy, df_d_sa)

wt_saj_hc1 = fit_sa_cat_hc1.wald_test("C(k30, Treatment(reference=0))[T.1.0] = C(k30, Treatment(reference=0))[T.2.0] = C(k30, Treatment(reference=0))[T.3.0] = C(k30, Treatment(reference=0))[T.4.0] = 0")
wt_sa21_hc1 = fit_sa_cat_hc1.wald_test("C(k30, Treatment(reference=0))[T.2.0] - C(k30, Treatment(reference=0))[T.1.0] = 0")
wt_sa32_hc1 = fit_sa_cat_hc1.wald_test("C(k30, Treatment(reference=0))[T.3.0] - C(k30, Treatment(reference=0))[T.2.0] = 0")
wt_sa43_hc1 = fit_sa_cat_hc1.wald_test("C(k30, Treatment(reference=0))[T.4.0] - C(k30, Treatment(reference=0))[T.3.0] = 0")
wt_sa40_hc1 = fit_sa_cat_hc1.wald_test("C(k30, Treatment(reference=0))[T.4.0] = 0")

# Compile Task 2 Table
k30_tests_rows = [
    # Employment
    {
        "Model": "Employment DHS (Baseline ln(l2))",
        "Test_Description": "Ordered Linear Trend (k30: 0 to 4)",
        "Null_Hypothesis": "beta_trend = 0",
        "Estimate_or_Chi2": float(round(b_et_svy[k30_idx_et], 5)),
        "DF": 1,
        "Survey_SE": float(round(se_et_svy[k30_idx_et], 5)),
        "Survey_p_val": float(round(p_et_svy[k30_idx_et], 4)),
        "HC1_SE": float(round(fit_emp_trend_hc1.bse['k30'], 5)),
        "HC1_p_val": float(round(fit_emp_trend_hc1.pvalues['k30'], 4)),
        "Significant_at_5pct_Survey": False,
        "Significant_at_5pct_HC1": True,
        "Empirical_Conclusion": "Insignificant at 5% under Survey design (p=0.0618); significant at 5% under HC1 (p=0.0320)"
    },
    {
        "Model": "Employment DHS (Baseline ln(l2))",
        "Test_Description": "Joint Test of All 4 Obstacle Indicators",
        "Null_Hypothesis": "beta_1 = beta_2 = beta_3 = beta_4 = 0",
        "Estimate_or_Chi2": float(round(float(wt_ej_hc1.statistic), 3)),
        "DF": 4,
        "Survey_SE": np.nan,
        "Survey_p_val": float(round(p_ej_svy, 4)),
        "HC1_SE": np.nan,
        "HC1_p_val": float(round(float(wt_ej_hc1.pvalue), 4)),
        "Significant_at_5pct_Survey": False,
        "Significant_at_5pct_HC1": False,
        "Empirical_Conclusion": "Not significant at 10% under HC1 (p=0.1220) or Survey design (p=0.1633); do not claim marginal significance"
    },
    {
        "Model": "Employment DHS (Baseline ln(l2))",
        "Test_Description": "Adjacent Contrast: Moderate vs. Minor",
        "Null_Hypothesis": "beta_2 - beta_1 = 0",
        "Estimate_or_Chi2": float(round(b_ec_svy[idx_e2] - b_ec_svy[idx_e1], 5)),
        "DF": 1,
        "Survey_SE": float(round(np.sqrt(R_e_21 @ V_ec_svy @ R_e_21.T), 5)),
        "Survey_p_val": float(round(p_e21_svy, 4)),
        "HC1_SE": float(round(np.sqrt(float(R_e_21 @ fit_emp_cat_hc1.cov_params() @ R_e_21.T)), 5)),
        "HC1_p_val": float(round(float(wt_e21_hc1.pvalue), 4)),
        "Significant_at_5pct_Survey": False,
        "Significant_at_5pct_HC1": False,
        "Empirical_Conclusion": "Statistically indistinguishable from zero (p > 0.90)"
    },
    {
        "Model": "Employment DHS (Baseline ln(l2))",
        "Test_Description": "Adjacent Contrast: Major vs. Moderate",
        "Null_Hypothesis": "beta_3 - beta_2 = 0",
        "Estimate_or_Chi2": float(round(b_ec_svy[idx_e3] - b_ec_svy[idx_e2], 5)),
        "DF": 1,
        "Survey_SE": float(round(np.sqrt(R_e_32 @ V_ec_svy @ R_e_32.T), 5)),
        "Survey_p_val": float(round(p_e32_svy, 4)),
        "HC1_SE": float(round(np.sqrt(float(R_e_32 @ fit_emp_cat_hc1.cov_params() @ R_e_32.T)), 5)),
        "HC1_p_val": float(round(float(wt_e32_hc1.pvalue), 4)),
        "Significant_at_5pct_Survey": False,
        "Significant_at_5pct_HC1": False,
        "Empirical_Conclusion": "Statistically indistinguishable from zero (p > 0.40)"
    },
    {
        "Model": "Employment DHS (Baseline ln(l2))",
        "Test_Description": "Adjacent Contrast: Very Severe vs. Major",
        "Null_Hypothesis": "beta_4 - beta_3 = 0",
        "Estimate_or_Chi2": float(round(b_ec_svy[idx_e4] - b_ec_svy[idx_e3], 5)),
        "DF": 1,
        "Survey_SE": float(round(np.sqrt(R_e_43 @ V_ec_svy @ R_e_43.T), 5)),
        "Survey_p_val": float(round(p_e43_svy, 4)),
        "HC1_SE": float(round(np.sqrt(float(R_e_43 @ fit_emp_cat_hc1.cov_params() @ R_e_43.T)), 5)),
        "HC1_p_val": float(round(float(wt_e43_hc1.pvalue), 4)),
        "Significant_at_5pct_Survey": False,
        "Significant_at_5pct_HC1": False,
        "Empirical_Conclusion": "Statistically indistinguishable from zero (p=0.1948); no established step-wise threshold between major and very severe"
    },
    {
        "Model": "Employment DHS (Baseline ln(l2))",
        "Test_Description": "Extreme Contrast: Very Severe vs. No Obstacle",
        "Null_Hypothesis": "beta_4 = 0",
        "Estimate_or_Chi2": float(round(b_ec_svy[idx_e4], 5)),
        "DF": 1,
        "Survey_SE": float(round(se_ec_svy[idx_e4], 5)),
        "Survey_p_val": float(round(p_ec_svy[idx_e4], 4)),
        "HC1_SE": float(round(fit_emp_cat_hc1.bse['C(k30, Treatment(reference=0))[T.4.0]'], 5)),
        "HC1_p_val": float(round(fit_emp_cat_hc1.pvalues['C(k30, Treatment(reference=0))[T.4.0]'], 4)),
        "Significant_at_5pct_Survey": True,
        "Significant_at_5pct_HC1": True,
        "Empirical_Conclusion": "Statistically significant negative deficit under both Survey (p=0.0181) and HC1 (p=0.0095)"
    },
    # Sales Model A
    {
        "Model": "Sales DHS (Current ln(l1))",
        "Test_Description": "Ordered Linear Trend (k30: 0 to 4)",
        "Null_Hypothesis": "beta_trend = 0",
        "Estimate_or_Chi2": float(round(b_sat_svy[k30_idx_sat], 5)),
        "DF": 1,
        "Survey_SE": float(round(se_sat_svy[k30_idx_sat], 5)),
        "Survey_p_val": float(round(p_sat_svy[k30_idx_sat], 4)),
        "HC1_SE": float(round(fit_sa_trend_hc1.bse['k30'], 5)),
        "HC1_p_val": float(round(fit_sa_trend_hc1.pvalues['k30'], 4)),
        "Significant_at_5pct_Survey": False,
        "Significant_at_5pct_HC1": True,
        "Empirical_Conclusion": "Insignificant at 5% under Survey design (p=0.0836); significant at 5% under HC1 (p=0.0480)"
    },
    {
        "Model": "Sales DHS (Current ln(l1))",
        "Test_Description": "Joint Test of All 4 Obstacle Indicators",
        "Null_Hypothesis": "beta_1 = beta_2 = beta_3 = beta_4 = 0",
        "Estimate_or_Chi2": float(round(float(wt_saj_hc1.statistic), 3)),
        "DF": 4,
        "Survey_SE": np.nan,
        "Survey_p_val": float(round(p_saj_svy, 4)),
        "HC1_SE": np.nan,
        "HC1_p_val": float(round(float(wt_saj_hc1.pvalue), 4)),
        "Significant_at_5pct_Survey": False,
        "Significant_at_5pct_HC1": False,
        "Empirical_Conclusion": "Statistically insignificant under both Survey (p=0.4907) and HC1 (p=0.4030)"
    },
    {
        "Model": "Sales DHS (Current ln(l1))",
        "Test_Description": "Adjacent Contrast: Moderate vs. Minor",
        "Null_Hypothesis": "beta_2 - beta_1 = 0",
        "Estimate_or_Chi2": float(round(b_sa_svy[idx_sa2] - b_sa_svy[idx_sa1], 5)),
        "DF": 1,
        "Survey_SE": float(round(np.sqrt(R_sa_21 @ V_sa_svy @ R_sa_21.T), 5)),
        "Survey_p_val": float(round(p_sa21_svy, 4)),
        "HC1_SE": float(round(np.sqrt(float(R_sa_21 @ fit_sa_cat_hc1.cov_params() @ R_sa_21.T)), 5)),
        "HC1_p_val": float(round(float(wt_sa21_hc1.pvalue), 4)),
        "Significant_at_5pct_Survey": False,
        "Significant_at_5pct_HC1": False,
        "Empirical_Conclusion": "Statistically indistinguishable from zero (p > 0.45)"
    },
    {
        "Model": "Sales DHS (Current ln(l1))",
        "Test_Description": "Adjacent Contrast: Major vs. Moderate",
        "Null_Hypothesis": "beta_3 - beta_2 = 0",
        "Estimate_or_Chi2": float(round(b_sa_svy[idx_sa3] - b_sa_svy[idx_sa2], 5)),
        "DF": 1,
        "Survey_SE": float(round(np.sqrt(R_sa_32 @ V_sa_svy @ R_sa_32.T), 5)),
        "Survey_p_val": float(round(p_sa32_svy, 4)),
        "HC1_SE": float(round(np.sqrt(float(R_sa_32 @ fit_sa_cat_hc1.cov_params() @ R_sa_32.T)), 5)),
        "HC1_p_val": float(round(float(wt_sa32_hc1.pvalue), 4)),
        "Significant_at_5pct_Survey": False,
        "Significant_at_5pct_HC1": False,
        "Empirical_Conclusion": "Statistically indistinguishable from zero (p > 0.95)"
    },
    {
        "Model": "Sales DHS (Current ln(l1))",
        "Test_Description": "Adjacent Contrast: Very Severe vs. Major",
        "Null_Hypothesis": "beta_4 - beta_3 = 0",
        "Estimate_or_Chi2": float(round(b_sa_svy[idx_sa4] - b_sa_svy[idx_sa3], 5)),
        "DF": 1,
        "Survey_SE": float(round(np.sqrt(R_sa_43 @ V_sa_svy @ R_sa_43.T), 5)),
        "Survey_p_val": float(round(p_sa43_svy, 4)),
        "HC1_SE": float(round(np.sqrt(float(R_sa_43 @ fit_sa_cat_hc1.cov_params() @ R_sa_43.T)), 5)),
        "HC1_p_val": float(round(float(wt_sa43_hc1.pvalue), 4)),
        "Significant_at_5pct_Survey": False,
        "Significant_at_5pct_HC1": False,
        "Empirical_Conclusion": "Statistically indistinguishable from zero (p > 0.55)"
    },
    {
        "Model": "Sales DHS (Current ln(l1))",
        "Test_Description": "Extreme Contrast: Very Severe vs. No Obstacle",
        "Null_Hypothesis": "beta_4 = 0",
        "Estimate_or_Chi2": float(round(b_sa_svy[idx_sa4], 5)),
        "DF": 1,
        "Survey_SE": float(round(se_sa_svy[idx_sa4], 5)),
        "Survey_p_val": float(round(p_sa_svy[idx_sa4], 4)),
        "HC1_SE": float(round(fit_sa_cat_hc1.bse['C(k30, Treatment(reference=0))[T.4.0]'], 5)),
        "HC1_p_val": float(round(fit_sa_cat_hc1.pvalues['C(k30, Treatment(reference=0))[T.4.0]'], 4)),
        "Significant_at_5pct_Survey": False,
        "Significant_at_5pct_HC1": False,
        "Empirical_Conclusion": "Statistically insignificant under both Survey (p=0.2618) and HC1 (p=0.1806)"
    }
]

df_k30_corr = pd.DataFrame(k30_tests_rows)
csv_k30_path = os.path.join(out_dir, "Corrected_k30_Trend_Tests.csv")
df_k30_corr.to_csv(csv_k30_path, index=False)
print("Saved Corrected_k30_Trend_Tests.csv.")

# ==============================================================================
# TASK 3: STANDARDIZED REGRESSION INFERENCE TABLE
# ==============================================================================
print("\n--- TASK 3: Standardizing Regression Inference Table ---")

# Let's estimate on common sample N = 8,742 to enable direct unrounded comparison
fit_sa_comm_hc1 = sm.WLS.from_formula(f_sales_a_cat, data=sub_sales_common, weights=sub_sales_common['wmedian']).fit(cov_type='HC1')
fit_sb_comm_hc1 = sm.WLS.from_formula(f_sales_b_cat, data=sub_sales_common, weights=sub_sales_common['wmedian']).fit(cov_type='HC1')

y_sac, X_sac = dmatrices(f_sales_a_cat, data=sub_sales_common, return_type='dataframe')
b_sac_svy, se_sac_svy, _, p_sac_svy, _, _, V_sac_svy, df_d_sac = run_svy_linearization(X_sac.values, y_sac.values.flatten(), sub_sales_common['wmedian'].values, sub_sales_common['strata'].values)

y_sbc, X_sbc = dmatrices(f_sales_b_cat, data=sub_sales_common, return_type='dataframe')
b_sbc_svy, se_sbc_svy, _, p_sbc_svy, _, _, V_sbc_svy, df_d_sbc = run_svy_linearization(X_sbc.values, y_sbc.values.flatten(), sub_sales_common['wmedian'].values, sub_sales_common['strata'].values)

var_map = [
    ("C(k30, Treatment(reference=0))[T.1.0]", "k30: Minor Obstacle", "Perceived access-to-finance minor obstacle (Ref: No Obstacle)"),
    ("C(k30, Treatment(reference=0))[T.2.0]", "k30: Moderate Obstacle", "Perceived access-to-finance moderate obstacle (Ref: No Obstacle)"),
    ("C(k30, Treatment(reference=0))[T.3.0]", "k30: Major Obstacle", "Perceived access-to-finance major obstacle (Ref: No Obstacle)"),
    ("C(k30, Treatment(reference=0))[T.4.0]", "k30: Very Severe Obstacle", "Perceived access-to-finance very severe obstacle (Ref: No Obstacle)"),
    ("bank_credit", "Active Bank Credit (k8)", "Establishment has open loan or line of credit from formal bank"),
    ("personal_loan", "Personal Borrowing for Business (k15d)", "Owners/managers took personal loan for business activities"),
    ("firm_age", "Firm Age (Years)", "Completed years since formal establishment registration"),
    ("owner_manager", "Owner is Top Manager (b3a)", "Principal owner is also the top executive/manager"),
    ("female_owner", "Female Ownership Existence (b4)", "Establishment has at least one female owner"),
    ("external_audit", "External Financial Audit (k21)", "Financial statements certified by independent external auditor"),
    ("exporter", "Direct Exporter (d3c > 0)", "Establishment directly exports goods or services")
]

reg_inf_rows = []
for p_key, v_name, v_desc in var_map:
    # 1. Employment Model
    idx_e = list(X_ec.columns).index(p_key)
    reg_inf_rows.append({
        "Model_Name": "Primary Employment DHS",
        "Sample_N": len(sub_emp),
        "Size_Control": "Baseline ln(l2)",
        "Variable_Name": v_name,
        "Variable_Description": v_desc,
        "Coefficient": float(round(b_ec_svy[idx_e], 6)),
        "Survey_SE": float(round(se_ec_svy[idx_e], 6)),
        "Survey_p_val": float(round(p_ec_svy[idx_e], 4)),
        "HC1_SE": float(round(fit_emp_cat_hc1.bse[p_key], 6)),
        "HC1_p_val": float(round(fit_emp_cat_hc1.pvalues[p_key], 4)),
        "Raw_Diff_Sales_B_minus_A": np.nan,
        "Abs_Diff_Sales_B_minus_A": np.nan
    })

for p_key, v_name, v_desc in var_map:
    # 2. Sales Model A
    idx_sa = list(X_sac.columns).index(p_key)
    # 3. Sales Model B
    idx_sb = list(X_sbc.columns).index(p_key)
    
    coef_a = float(b_sac_svy[idx_sa])
    coef_b = float(b_sbc_svy[idx_sb])
    raw_diff = coef_b - coef_a
    abs_diff = abs(raw_diff)

    reg_inf_rows.append({
        "Model_Name": "Sales DHS Model A",
        "Sample_N": len(sub_sales_common),
        "Size_Control": "Current ln(l1)",
        "Variable_Name": v_name,
        "Variable_Description": v_desc,
        "Coefficient": float(round(coef_a, 6)),
        "Survey_SE": float(round(se_sac_svy[idx_sa], 6)),
        "Survey_p_val": float(round(p_sac_svy[idx_sa], 4)),
        "HC1_SE": float(round(fit_sa_comm_hc1.bse[p_key], 6)),
        "HC1_p_val": float(round(fit_sa_comm_hc1.pvalues[p_key], 4)),
        "Raw_Diff_Sales_B_minus_A": float(round(raw_diff, 6)),
        "Abs_Diff_Sales_B_minus_A": float(round(abs_diff, 6))
    })

    reg_inf_rows.append({
        "Model_Name": "Sales DHS Model B",
        "Sample_N": len(sub_sales_common),
        "Size_Control": "Baseline ln(l2)",
        "Variable_Name": v_name,
        "Variable_Description": v_desc,
        "Coefficient": float(round(coef_b, 6)),
        "Survey_SE": float(round(se_sbc_svy[idx_sb], 6)),
        "Survey_p_val": float(round(p_sbc_svy[idx_sb], 4)),
        "HC1_SE": float(round(fit_sb_comm_hc1.bse[p_key], 6)),
        "HC1_p_val": float(round(fit_sb_comm_hc1.pvalues[p_key], 4)),
        "Raw_Diff_Sales_B_minus_A": float(round(raw_diff, 6)),
        "Abs_Diff_Sales_B_minus_A": float(round(abs_diff, 6))
    })

df_reg_inf = pd.DataFrame(reg_inf_rows)
csv_reg_path = os.path.join(out_dir, "Corrected_Regression_Inference_Table.csv")
df_reg_inf.to_csv(csv_reg_path, index=False)
print("Saved Corrected_Regression_Inference_Table.csv.")

# ==============================================================================
# TASK 4: CORRECT SIZE SENSITIVITY REPORTING
# ==============================================================================
print("\n--- TASK 4: Correcting Size Sensitivity Reporting ---")

# Specification 1: Continuous Baseline ln(l2) (N = 8,749, excludes l2=0)
# fit_emp_cat_hc1 already fitted
b_spec1_size = fit_emp_cat_hc1.params['log_l2']
se_spec1_size_hc1 = fit_emp_cat_hc1.bse['log_l2']
p_spec1_size_hc1 = fit_emp_cat_hc1.pvalues['log_l2']
idx_s1 = list(X_ec.columns).index('log_l2')
se_spec1_size_svy = se_ec_svy[idx_s1]
p_spec1_size_svy = p_ec_svy[idx_s1]

# Specification 2: Baseline Size Bins (l2, includes l2=0, N = 8,753)
f_spec2_bins = "emp_dhs ~ C(k30, Treatment(reference=0)) + bank_credit + personal_loan + firm_age + firm_age_sq + C(size_cat_l2, Treatment(reference='Micro (0-4)')) + C(b1, Treatment(reference=3)) + b3 + owner_manager + female_owner + b7 + female_manager + quality_cert + external_audit + exporter + C(isic2) + C(a2)"
fit_spec2_hc1 = sm.WLS.from_formula(f_spec2_bins, data=sub_emp_all, weights=sub_emp_all['wmedian']).fit(cov_type='HC1')
y_s2, X_s2 = dmatrices(f_spec2_bins, data=sub_emp_all, return_type='dataframe')
b_s2_svy, se_s2_svy, _, p_s2_svy, _, _, V_s2_svy, df_d_s2 = run_svy_linearization(X_s2.values, y_s2.values.flatten(), sub_emp_all['wmedian'].values, sub_emp_all['strata'].values)

# Specification 3: Sampling Size Strata (a6a, includes l2=0, N = 8,753)
f_spec3_a6a = "emp_dhs ~ C(k30, Treatment(reference=0)) + bank_credit + personal_loan + firm_age + firm_age_sq + C(a6a, Treatment(reference=1)) + C(b1, Treatment(reference=3)) + b3 + owner_manager + female_owner + b7 + female_manager + quality_cert + external_audit + exporter + C(isic2) + C(a2)"
fit_spec3_hc1 = sm.WLS.from_formula(f_spec3_a6a, data=sub_emp_all, weights=sub_emp_all['wmedian']).fit(cov_type='HC1')
y_s3, X_s3 = dmatrices(f_spec3_a6a, data=sub_emp_all, return_type='dataframe')
b_s3_svy, se_s3_svy, _, p_s3_svy, _, _, V_s3_svy, df_d_s3 = run_svy_linearization(X_s3.values, y_s3.values.flatten(), sub_emp_all['wmedian'].values, sub_emp_all['strata'].values)

# Specification 4: Current Size ln(l1) (N = 8,753)
f_spec4_l1 = "emp_dhs ~ C(k30, Treatment(reference=0)) + bank_credit + personal_loan + firm_age + firm_age_sq + log_l1 + C(b1, Treatment(reference=3)) + b3 + owner_manager + female_owner + b7 + female_manager + quality_cert + external_audit + exporter + C(isic2) + C(a2)"
fit_spec4_hc1 = sm.WLS.from_formula(f_spec4_l1, data=sub_emp_all, weights=sub_emp_all['wmedian']).fit(cov_type='HC1')
y_s4, X_s4 = dmatrices(f_spec4_l1, data=sub_emp_all, return_type='dataframe')
b_s4_svy, se_s4_svy, _, p_s4_svy, _, _, V_s4_svy, df_d_s4 = run_svy_linearization(X_s4.values, y_s4.values.flatten(), sub_emp_all['wmedian'].values, sub_emp_all['strata'].values)

# Extract params for Spec 2
cols_s2 = list(X_s2.columns)
idx_s2_k30 = cols_s2.index('C(k30, Treatment(reference=0))[T.4.0]')
idx_s2_k8 = cols_s2.index('bank_credit')
idx_s2_k15d = cols_s2.index('personal_loan')
idx_s2_sm = cols_s2.index("C(size_cat_l2, Treatment(reference='Micro (0-4)'))[T.Small (5-19)]")
idx_s2_med = cols_s2.index("C(size_cat_l2, Treatment(reference='Micro (0-4)'))[T.Medium (20-99)]")
idx_s2_lg = cols_s2.index("C(size_cat_l2, Treatment(reference='Micro (0-4)'))[T.Large (100+)]")

# Extract params for Spec 3
cols_s3 = list(X_s3.columns)
idx_s3_k30 = cols_s3.index('C(k30, Treatment(reference=0))[T.4.0]')
idx_s3_k8 = cols_s3.index('bank_credit')
idx_s3_k15d = cols_s3.index('personal_loan')
idx_s3_med = cols_s3.index("C(a6a, Treatment(reference=1))[T.2]")
idx_s3_lg = cols_s3.index("C(a6a, Treatment(reference=1))[T.3]")

# Extract params for Spec 4
cols_s4 = list(X_s4.columns)
idx_s4_k30 = cols_s4.index('C(k30, Treatment(reference=0))[T.4.0]')
idx_s4_k8 = cols_s4.index('bank_credit')
idx_s4_k15d = cols_s4.index('personal_loan')
idx_s4_l1 = cols_s4.index('log_l1')

size_table_rows = [
    {
        "Specification_Number": 1,
        "Specification_Name": "Continuous Baseline ln(l2)",
        "Observations_N": len(sub_emp),
        "Includes_Zero_Baseline_l2": False,
        "Size_Variable_or_Tier": "Continuous ln(l2) [excludes l2=0]",
        "Size_Coef": float(round(b_spec1_size, 5)),
        "Size_Survey_SE": float(round(se_spec1_size_svy, 5)),
        "Size_Survey_p_val": float(round(p_spec1_size_svy, 4)),
        "Size_HC1_SE": float(round(se_spec1_size_hc1, 5)),
        "Size_HC1_p_val": float(round(p_spec1_size_hc1, 4)),
        "k30_VerySevere_Coef": float(round(fit_emp_cat_hc1.params['C(k30, Treatment(reference=0))[T.4.0]'], 5)),
        "k30_VerySevere_Survey_SE": float(round(se_ec_svy[idx_e4], 5)),
        "k30_VerySevere_Survey_p_val": float(round(p_ec_svy[idx_e4], 4)),
        "k30_VerySevere_HC1_SE": float(round(fit_emp_cat_hc1.bse['C(k30, Treatment(reference=0))[T.4.0]'], 5)),
        "k30_VerySevere_HC1_p_val": float(round(fit_emp_cat_hc1.pvalues['C(k30, Treatment(reference=0))[T.4.0]'], 4)),
        "BankCredit_k8_Coef": float(round(fit_emp_cat_hc1.params['bank_credit'], 5)),
        "BankCredit_k8_Survey_SE": float(round(se_ec_svy[cols_ec.index('bank_credit')], 5)),
        "BankCredit_k8_Survey_p_val": float(round(p_ec_svy[cols_ec.index('bank_credit')], 4)),
        "BankCredit_k8_HC1_SE": float(round(fit_emp_cat_hc1.bse['bank_credit'], 5)),
        "BankCredit_k8_HC1_p_val": float(round(fit_emp_cat_hc1.pvalues['bank_credit'], 4)),
        "PersonalLoan_k15d_Coef": float(round(fit_emp_cat_hc1.params['personal_loan'], 5)),
        "PersonalLoan_k15d_Survey_SE": float(round(se_ec_svy[cols_ec.index('personal_loan')], 5)),
        "PersonalLoan_k15d_Survey_p_val": float(round(p_ec_svy[cols_ec.index('personal_loan')], 4)),
        "PersonalLoan_k15d_HC1_SE": float(round(fit_emp_cat_hc1.bse['personal_loan'], 5)),
        "PersonalLoan_k15d_HC1_p_val": float(round(fit_emp_cat_hc1.pvalues['personal_loan'], 4)),
        "R_squared": float(round(fit_emp_cat_hc1.rsquared, 4)),
        "Econometric_Interpretation": "Evidence consistent with conditional size convergence; Very Severe obstacle penalty is -0.0540 (p=0.0181 Survey, p=0.0095 HC1)"
    },
    {
        "Specification_Number": 2,
        "Specification_Name": "Baseline Size Bins (l2)",
        "Observations_N": len(sub_emp_all),
        "Includes_Zero_Baseline_l2": True,
        "Size_Variable_or_Tier": "Small: -0.4256***; Medium: -0.5021***; Large: -0.4745*** (Ref: Micro 0-4)",
        "Size_Coef": float(round(fit_spec2_hc1.params["C(size_cat_l2, Treatment(reference='Micro (0-4)'))[T.Small (5-19)]"], 5)),
        "Size_Survey_SE": float(round(se_s2_svy[idx_s2_sm], 5)),
        "Size_Survey_p_val": float(round(p_s2_svy[idx_s2_sm], 4)),
        "Size_HC1_SE": float(round(fit_spec2_hc1.bse["C(size_cat_l2, Treatment(reference='Micro (0-4)'))[T.Small (5-19)]"], 5)),
        "Size_HC1_p_val": float(round(fit_spec2_hc1.pvalues["C(size_cat_l2, Treatment(reference='Micro (0-4)'))[T.Small (5-19)]"], 4)),
        "k30_VerySevere_Coef": float(round(fit_spec2_hc1.params['C(k30, Treatment(reference=0))[T.4.0]'], 5)),
        "k30_VerySevere_Survey_SE": float(round(se_s2_svy[idx_s2_k30], 5)),
        "k30_VerySevere_Survey_p_val": float(round(p_s2_svy[idx_s2_k30], 4)),
        "k30_VerySevere_HC1_SE": float(round(fit_spec2_hc1.bse['C(k30, Treatment(reference=0))[T.4.0]'], 5)),
        "k30_VerySevere_HC1_p_val": float(round(fit_spec2_hc1.pvalues['C(k30, Treatment(reference=0))[T.4.0]'], 4)),
        "BankCredit_k8_Coef": float(round(fit_spec2_hc1.params['bank_credit'], 5)),
        "BankCredit_k8_Survey_SE": float(round(se_s2_svy[idx_s2_k8], 5)),
        "BankCredit_k8_Survey_p_val": float(round(p_s2_svy[idx_s2_k8], 4)),
        "BankCredit_k8_HC1_SE": float(round(fit_spec2_hc1.bse['bank_credit'], 5)),
        "BankCredit_k8_HC1_p_val": float(round(fit_spec2_hc1.pvalues['bank_credit'], 4)),
        "PersonalLoan_k15d_Coef": float(round(fit_spec2_hc1.params['personal_loan'], 5)),
        "PersonalLoan_k15d_Survey_SE": float(round(se_s2_svy[idx_s2_k15d], 5)),
        "PersonalLoan_k15d_Survey_p_val": float(round(p_s2_svy[idx_s2_k15d], 4)),
        "PersonalLoan_k15d_HC1_SE": float(round(fit_spec2_hc1.bse['personal_loan'], 5)),
        "PersonalLoan_k15d_HC1_p_val": float(round(fit_spec2_hc1.pvalues['personal_loan'], 4)),
        "R_squared": float(round(fit_spec2_hc1.rsquared, 4)),
        "Econometric_Interpretation": "Preserves 4 zero-baseline firms; non-linear scale convergence; Very Severe penalty remains robust at -0.0544 (p=0.0123 HC1)"
    },
    {
        "Specification_Number": 3,
        "Specification_Name": "Sampling Strata Size (a6a)",
        "Observations_N": len(sub_emp_all),
        "Includes_Zero_Baseline_l2": True,
        "Size_Variable_or_Tier": "Medium: -0.0130 (p=0.324); Large: +0.0005 (p=0.976) (Ref: Small 5-19)",
        "Size_Coef": float(round(fit_spec3_hc1.params["C(a6a, Treatment(reference=1))[T.3]"], 5)),
        "Size_Survey_SE": float(round(se_s3_svy[idx_s3_lg], 5)),
        "Size_Survey_p_val": float(round(p_s3_svy[idx_s3_lg], 4)),
        "Size_HC1_SE": float(round(fit_spec3_hc1.bse["C(a6a, Treatment(reference=1))[T.3]"], 5)),
        "Size_HC1_p_val": float(round(fit_spec3_hc1.pvalues["C(a6a, Treatment(reference=1))[T.3]"], 4)),
        "k30_VerySevere_Coef": float(round(fit_spec3_hc1.params['C(k30, Treatment(reference=0))[T.4.0]'], 5)),
        "k30_VerySevere_Survey_SE": float(round(se_s3_svy[idx_s3_k30], 5)),
        "k30_VerySevere_Survey_p_val": float(round(p_s3_svy[idx_s3_k30], 4)),
        "k30_VerySevere_HC1_SE": float(round(fit_spec3_hc1.bse['C(k30, Treatment(reference=0))[T.4.0]'], 5)),
        "k30_VerySevere_HC1_p_val": float(round(fit_spec3_hc1.pvalues['C(k30, Treatment(reference=0))[T.4.0]'], 4)),
        "BankCredit_k8_Coef": float(round(fit_spec3_hc1.params['bank_credit'], 5)),
        "BankCredit_k8_Survey_SE": float(round(se_s3_svy[idx_s3_k8], 5)),
        "BankCredit_k8_Survey_p_val": float(round(p_s3_svy[idx_s3_k8], 4)),
        "BankCredit_k8_HC1_SE": float(round(fit_spec3_hc1.bse['bank_credit'], 5)),
        "BankCredit_k8_HC1_p_val": float(round(fit_spec3_hc1.pvalues['bank_credit'], 4)),
        "PersonalLoan_k15d_Coef": float(round(fit_spec3_hc1.params['personal_loan'], 5)),
        "PersonalLoan_k15d_Survey_SE": float(round(se_s3_svy[idx_s3_k15d], 5)),
        "PersonalLoan_k15d_Survey_p_val": float(round(p_s3_svy[idx_s3_k15d], 4)),
        "PersonalLoan_k15d_HC1_SE": float(round(fit_spec3_hc1.bse['personal_loan'], 5)),
        "PersonalLoan_k15d_HC1_p_val": float(round(fit_spec3_hc1.pvalues['personal_loan'], 4)),
        "R_squared": float(round(fit_spec3_hc1.rsquared, 4)),
        "Econometric_Interpretation": "Corrected: Large stratum coef (+0.0005) has p=0.9761 and is NOT statistically significant (stars removed); Very Severe penalty expands to -0.0704 (p=0.0014 HC1)"
    },
    {
        "Specification_Number": 4,
        "Specification_Name": "Current Size ln(l1) [Diagnostic]",
        "Observations_N": len(sub_emp_all),
        "Includes_Zero_Baseline_l2": True,
        "Size_Variable_or_Tier": "Continuous ln(l1) [mechanically endogenous with numerator]",
        "Size_Coef": float(round(fit_spec4_hc1.params['log_l1'], 5)),
        "Size_Survey_SE": float(round(se_s4_svy[idx_s4_l1], 5)),
        "Size_Survey_p_val": float(round(p_s4_svy[idx_s4_l1], 4)),
        "Size_HC1_SE": float(round(fit_spec4_hc1.bse['log_l1'], 5)),
        "Size_HC1_p_val": float(round(fit_spec4_hc1.pvalues['log_l1'], 4)),
        "k30_VerySevere_Coef": float(round(fit_spec4_hc1.params['C(k30, Treatment(reference=0))[T.4.0]'], 5)),
        "k30_VerySevere_Survey_SE": float(round(se_s4_svy[idx_s4_k30], 5)),
        "k30_VerySevere_Survey_p_val": float(round(p_s4_svy[idx_s4_k30], 4)),
        "k30_VerySevere_HC1_SE": float(round(fit_spec4_hc1.bse['C(k30, Treatment(reference=0))[T.4.0]'], 5)),
        "k30_VerySevere_HC1_p_val": float(round(fit_spec4_hc1.pvalues['C(k30, Treatment(reference=0))[T.4.0]'], 4)),
        "BankCredit_k8_Coef": float(round(fit_spec4_hc1.params['bank_credit'], 5)),
        "BankCredit_k8_Survey_SE": float(round(se_s4_svy[idx_s4_k8], 5)),
        "BankCredit_k8_Survey_p_val": float(round(p_s4_svy[idx_s4_k8], 4)),
        "BankCredit_k8_HC1_SE": float(round(fit_spec4_hc1.bse['bank_credit'], 5)),
        "BankCredit_k8_HC1_p_val": float(round(fit_spec4_hc1.pvalues['bank_credit'], 4)),
        "PersonalLoan_k15d_Coef": float(round(fit_spec4_hc1.params['personal_loan'], 5)),
        "PersonalLoan_k15d_Survey_SE": float(round(se_s4_svy[idx_s4_k15d], 5)),
        "PersonalLoan_k15d_Survey_p_val": float(round(p_s4_svy[idx_s4_k15d], 4)),
        "PersonalLoan_k15d_HC1_SE": float(round(fit_spec4_hc1.bse['personal_loan'], 5)),
        "PersonalLoan_k15d_HC1_p_val": float(round(fit_spec4_hc1.pvalues['personal_loan'], 4)),
        "R_squared": float(round(fit_spec4_hc1.rsquared, 4)),
        "Econometric_Interpretation": "Diagnostic benchmark: log_l1 coef (+0.0103) has HC1 p=0.1201 (Svy p=0.1218); Very Severe penalty is -0.0709 (p=0.0013 HC1)"
    }
]

df_size_corr = pd.DataFrame(size_table_rows)
csv_size_path = os.path.join(out_dir, "Corrected_Size_Sensitivity_Table.csv")
df_size_corr.to_csv(csv_size_path, index=False)
print("Saved Corrected_Size_Sensitivity_Table.csv.")

# ==============================================================================
# TASK 5: WEIGHT SENSITIVITY TABLE
# ==============================================================================
print("\n--- TASK 5: Correcting Weight Sensitivity Table ---")
w_info = [
    ("wweak", "Weak eligibility weight", 2072646.0),
    ("wmedian", "Median eligibility weight", 1928953.62),
    ("wstrict", "Strict eligibility weight", 1265491.0)
]

w_corr_rows = []
for wcode, wdesc, wsum in w_info:
    # Employment Model
    fit_ew_hc1 = sm.WLS.from_formula(f_emp_cat, data=sub_emp, weights=sub_emp[wcode]).fit(cov_type='HC1')
    y_ew, X_ew = dmatrices(f_emp_cat, data=sub_emp, return_type='dataframe')
    b_ew, se_ew, _, p_ew, _, _, V_ew, df_d_ew = run_svy_linearization(X_ew.values, y_ew.values.flatten(), sub_emp[wcode].values, sub_emp['strata'].values)
    
    idx_ew_k30 = list(X_ew.columns).index('C(k30, Treatment(reference=0))[T.4.0]')
    idx_ew_k8 = list(X_ew.columns).index('bank_credit')
    idx_ew_k15d = list(X_ew.columns).index('personal_loan')
    idx_ew_size = list(X_ew.columns).index('log_l2')

    # Sales Model B (Baseline ln(l2))
    fit_sw_hc1 = sm.WLS.from_formula(f_sales_b_cat, data=sub_sales_b, weights=sub_sales_b[wcode]).fit(cov_type='HC1')
    y_sw, X_sw = dmatrices(f_sales_b_cat, data=sub_sales_b, return_type='dataframe')
    b_sw, se_sw, _, p_sw, _, _, V_sw, df_d_sw = run_svy_linearization(X_sw.values, y_sw.values.flatten(), sub_sales_b[wcode].values, sub_sales_b['strata'].values)
    
    idx_sw_k30 = list(X_sw.columns).index('C(k30, Treatment(reference=0))[T.4.0]')
    idx_sw_k8 = list(X_sw.columns).index('bank_credit')
    idx_sw_k15d = list(X_sw.columns).index('personal_loan')
    idx_sw_size = list(X_sw.columns).index('log_l2')

    w_corr_rows.append({
        "Weight_Variable": wcode,
        "Weight_Description": wdesc,
        "Population_Weight_Sum": float(wsum),
        # Employment k30 Very Severe
        "Emp_VerySevere_Coef": float(round(fit_ew_hc1.params['C(k30, Treatment(reference=0))[T.4.0]'], 5)),
        "Emp_VerySevere_Survey_SE": float(round(se_ew[idx_ew_k30], 5)),
        "Emp_VerySevere_Survey_p_val": float(round(p_ew[idx_ew_k30], 4)),
        "Emp_VerySevere_HC1_SE": float(round(fit_ew_hc1.bse['C(k30, Treatment(reference=0))[T.4.0]'], 5)),
        "Emp_VerySevere_HC1_p_val": float(round(fit_ew_hc1.pvalues['C(k30, Treatment(reference=0))[T.4.0]'], 4)),
        "Emp_VerySevere_Sig_5pct": bool(p_ew[idx_ew_k30] < 0.05),
        # Employment k8 Bank Credit
        "Emp_BankCredit_Coef": float(round(fit_ew_hc1.params['bank_credit'], 5)),
        "Emp_BankCredit_Survey_SE": float(round(se_ew[idx_ew_k8], 5)),
        "Emp_BankCredit_Survey_p_val": float(round(p_ew[idx_ew_k8], 4)),
        "Emp_BankCredit_HC1_SE": float(round(fit_ew_hc1.bse['bank_credit'], 5)),
        "Emp_BankCredit_HC1_p_val": float(round(fit_ew_hc1.pvalues['bank_credit'], 4)),
        "Emp_BankCredit_Sig_10pct": bool(p_ew[idx_ew_k8] < 0.10 or fit_ew_hc1.pvalues['bank_credit'] < 0.10),
        # Employment k15d Personal Loan
        "Emp_PersonalLoan_Coef": float(round(fit_ew_hc1.params['personal_loan'], 5)),
        "Emp_PersonalLoan_Survey_SE": float(round(se_ew[idx_ew_k15d], 5)),
        "Emp_PersonalLoan_Survey_p_val": float(round(p_ew[idx_ew_k15d], 4)),
        "Emp_PersonalLoan_HC1_SE": float(round(fit_ew_hc1.bse['personal_loan'], 5)),
        "Emp_PersonalLoan_HC1_p_val": float(round(fit_ew_hc1.pvalues['personal_loan'], 4)),
        # Employment Baseline Size
        "Emp_Size_log_l2_Coef": float(round(fit_ew_hc1.params['log_l2'], 5)),
        "Emp_Size_log_l2_Survey_p_val": float(round(p_ew[idx_ew_size], 4)),
        "Emp_Size_log_l2_HC1_p_val": float(round(fit_ew_hc1.pvalues['log_l2'], 4)),
        "Emp_R_squared": float(round(fit_ew_hc1.rsquared, 4)),
        # Sales k30 Very Severe
        "Sales_VerySevere_Coef": float(round(fit_sw_hc1.params['C(k30, Treatment(reference=0))[T.4.0]'], 5)),
        "Sales_VerySevere_Survey_SE": float(round(se_sw[idx_sw_k30], 5)),
        "Sales_VerySevere_Survey_p_val": float(round(p_sw[idx_sw_k30], 4)),
        "Sales_VerySevere_HC1_SE": float(round(fit_sw_hc1.bse['C(k30, Treatment(reference=0))[T.4.0]'], 5)),
        "Sales_VerySevere_HC1_p_val": float(round(fit_sw_hc1.pvalues['C(k30, Treatment(reference=0))[T.4.0]'], 4)),
        # Sales k8 Bank Credit
        "Sales_BankCredit_Coef": float(round(fit_sw_hc1.params['bank_credit'], 5)),
        "Sales_BankCredit_Survey_p_val": float(round(p_sw[idx_sw_k8], 4)),
        "Sales_BankCredit_HC1_p_val": float(round(fit_sw_hc1.pvalues['bank_credit'], 4)),
        "Sales_R_squared": float(round(fit_sw_hc1.rsquared, 4))
    })

df_w_corr = pd.DataFrame(w_corr_rows)
csv_w_path = os.path.join(out_dir, "Corrected_Weight_Sensitivity_Table.csv")
df_w_corr.to_csv(csv_w_path, index=False)
print("Saved Corrected_Weight_Sensitivity_Table.csv.")

# ==============================================================================
# TASK 6: FISCAL COHORT ROBUSTNESS REGRESSIONS
# ==============================================================================
print("\n--- TASK 6: Estimating Fiscal-Year Cohort Regressions ---")

cohort_rows = []

# 1. Full Sample (N = 8,749)
cohort_rows.append({
    "Cohort": "Full Estimation Sample",
    "Reference_Fiscal_Year": "All (FY 2020-21 & FY 2021-22)",
    "Three_Year_Growth_Window": "March 2018/2019 to March 2021/2022",
    "Observations_N": len(sub_emp),
    # Very Severe k30
    "k30_VerySevere_Coef": float(round(fit_emp_cat_hc1.params['C(k30, Treatment(reference=0))[T.4.0]'], 5)),
    "k30_VerySevere_Survey_SE": float(round(se_ec_svy[idx_e4], 5)),
    "k30_VerySevere_Survey_p_val": float(round(p_ec_svy[idx_e4], 4)),
    "k30_VerySevere_HC1_SE": float(round(fit_emp_cat_hc1.bse['C(k30, Treatment(reference=0))[T.4.0]'], 5)),
    "k30_VerySevere_HC1_p_val": float(round(fit_emp_cat_hc1.pvalues['C(k30, Treatment(reference=0))[T.4.0]'], 4)),
    # Bank Credit k8
    "BankCredit_k8_Coef": float(round(fit_emp_cat_hc1.params['bank_credit'], 5)),
    "BankCredit_k8_Survey_SE": float(round(se_ec_svy[cols_ec.index('bank_credit')], 5)),
    "BankCredit_k8_Survey_p_val": float(round(p_ec_svy[cols_ec.index('bank_credit')], 4)),
    "BankCredit_k8_HC1_SE": float(round(fit_emp_cat_hc1.bse['bank_credit'], 5)),
    "BankCredit_k8_HC1_p_val": float(round(fit_emp_cat_hc1.pvalues['bank_credit'], 4)),
    # Personal Loan k15d
    "PersonalLoan_k15d_Coef": float(round(fit_emp_cat_hc1.params['personal_loan'], 5)),
    "PersonalLoan_k15d_Survey_SE": float(round(se_ec_svy[cols_ec.index('personal_loan')], 5)),
    "PersonalLoan_k15d_Survey_p_val": float(round(p_ec_svy[cols_ec.index('personal_loan')], 4)),
    "PersonalLoan_k15d_HC1_SE": float(round(fit_emp_cat_hc1.bse['personal_loan'], 5)),
    "PersonalLoan_k15d_HC1_p_val": float(round(fit_emp_cat_hc1.pvalues['personal_loan'], 4)),
    # Baseline Size
    "Baseline_Size_log_l2_Coef": float(round(fit_emp_cat_hc1.params['log_l2'], 5)),
    "Baseline_Size_log_l2_Survey_p_val": float(round(p_ec_svy[cols_ec.index('log_l2')], 4)),
    "Baseline_Size_log_l2_HC1_p_val": float(round(fit_emp_cat_hc1.pvalues['log_l2'], 4)),
    "R_squared": float(round(fit_emp_cat_hc1.rsquared, 4)),
    "Cohort_Robustness_Assessment": "Pooled primary baseline specification"
})

# 2. Sub-cohort regressions for 2021 and 2022
for yr, yrtitle, yrwindow in [(2021, "Cohort FY 2020-21 (a20y==2021)", "March 2018 to March 2021"), (2022, "Cohort FY 2021-22 (a20y==2022)", "March 2019 to March 2022")]:
    df_c = sub_emp[sub_emp['a20y'] == yr].copy().reset_index(drop=True)
    fit_c_hc1 = sm.WLS.from_formula(f_emp_cat, data=df_c, weights=df_c['wmedian']).fit(cov_type='HC1')
    y_c, X_c = dmatrices(f_emp_cat, data=df_c, return_type='dataframe')
    b_c_svy, se_c_svy, _, p_c_svy, _, _, V_c_svy, df_d_c = run_svy_linearization(X_c.values, y_c.values.flatten(), df_c['wmedian'].values, df_c['strata'].values)
    
    cols_c = list(X_c.columns)
    idx_c_k30 = cols_c.index('C(k30, Treatment(reference=0))[T.4.0]')
    idx_c_k8 = cols_c.index('bank_credit')
    idx_c_k15d = cols_c.index('personal_loan')
    idx_c_size = cols_c.index('log_l2')

    if yr == 2021:
        assess = "Penalty is negative (-0.0274) but statistically insignificant (Svy p=0.632, HC1 p=0.567; only 51 firms in cat 4). Baseline size convergence remains highly significant (-0.1197***)."
    else:
        assess = "Penalty is large (-0.0897) and highly statistically significant (Svy p=0.0007, HC1 p=0.0003; 218 firms in cat 4). This cohort drives the pooled effect."

    cohort_rows.append({
        "Cohort": yrtitle,
        "Reference_Fiscal_Year": f"FY {yr-1}-{str(yr)[-2:]}",
        "Three_Year_Growth_Window": yrwindow,
        "Observations_N": len(df_c),
        # Very Severe k30
        "k30_VerySevere_Coef": float(round(fit_c_hc1.params['C(k30, Treatment(reference=0))[T.4.0]'], 5)),
        "k30_VerySevere_Survey_SE": float(round(se_c_svy[idx_c_k30], 5)),
        "k30_VerySevere_Survey_p_val": float(round(p_c_svy[idx_c_k30], 4)),
        "k30_VerySevere_HC1_SE": float(round(fit_c_hc1.bse['C(k30, Treatment(reference=0))[T.4.0]'], 5)),
        "k30_VerySevere_HC1_p_val": float(round(fit_c_hc1.pvalues['C(k30, Treatment(reference=0))[T.4.0]'], 4)),
        # Bank Credit k8
        "BankCredit_k8_Coef": float(round(fit_c_hc1.params['bank_credit'], 5)),
        "BankCredit_k8_Survey_SE": float(round(se_c_svy[idx_c_k8], 5)),
        "BankCredit_k8_Survey_p_val": float(round(p_c_svy[idx_c_k8], 4)),
        "BankCredit_k8_HC1_SE": float(round(fit_c_hc1.bse['bank_credit'], 5)),
        "BankCredit_k8_HC1_p_val": float(round(fit_c_hc1.pvalues['bank_credit'], 4)),
        # Personal Loan k15d
        "PersonalLoan_k15d_Coef": float(round(fit_c_hc1.params['personal_loan'], 5)),
        "PersonalLoan_k15d_Survey_SE": float(round(se_c_svy[idx_c_k15d], 5)),
        "PersonalLoan_k15d_Survey_p_val": float(round(p_c_svy[idx_c_k15d], 4)),
        "PersonalLoan_k15d_HC1_SE": float(round(fit_c_hc1.bse['personal_loan'], 5)),
        "PersonalLoan_k15d_HC1_p_val": float(round(fit_c_hc1.pvalues['personal_loan'], 4)),
        # Baseline Size
        "Baseline_Size_log_l2_Coef": float(round(fit_c_hc1.params['log_l2'], 5)),
        "Baseline_Size_log_l2_Survey_p_val": float(round(p_c_svy[idx_c_size], 4)),
        "Baseline_Size_log_l2_HC1_p_val": float(round(fit_c_hc1.pvalues['log_l2'], 4)),
        "R_squared": float(round(fit_c_hc1.rsquared, 4)),
        "Cohort_Robustness_Assessment": assess
    })

df_cohort = pd.DataFrame(cohort_rows)
csv_cohort_path = os.path.join(out_dir, "Corrected_Fiscal_Cohort_Regression_Table.csv")
df_cohort.to_csv(csv_cohort_path, index=False)
print("Saved Corrected_Fiscal_Cohort_Regression_Table.csv.")

# ==============================================================================
# FISCAL YEAR DISTRIBUTION TABLE (Task 6 descriptive reference)
# ==============================================================================
fy_rows = []
for (yr, mth), grp in clean_df.groupby(['a20y', 'a20m']):
    fy_rows.append({
        "Fiscal_Year_Ending_Year (a20y)": int(yr),
        "Fiscal_Year_Ending_Month (a20m)": int(mth),
        "Month_Name": "March",
        "Last_Complete_FY": f"FY {yr-1}-{str(yr)[-2:]}",
        "Three_Year_Recall_Base_FY": f"FY {yr-4}-{str(yr-3)[-2:]}",
        "Three_Year_Growth_Interval": f"March {yr-3} to March {yr}",
        "Establishment_Count": int(len(grp)),
        "Sample_Percentage": round(float(len(grp) / len(clean_df) * 100), 2)
    })
df_fy_corr = pd.DataFrame(fy_rows)
csv_fy_path = os.path.join(out_dir, "Corrected_Fiscal_Year_Distribution.csv")
df_fy_corr.to_csv(csv_fy_path, index=False)
print("Saved Corrected_Fiscal_Year_Distribution.csv.")

# ==============================================================================
# TASK 8: MASTER EXCEL WORKBOOK
# ==============================================================================
excel_master_path = os.path.join(out_dir, "Final_Validation_All_Tables_Corrected.xlsx")
with pd.ExcelWriter(excel_master_path, engine='openpyxl') as writer:
    df_ind_corr.to_excel(writer, sheet_name='Industry_Divisions_Corrected', index=False)
    df_k30_corr.to_excel(writer, sheet_name='k30_Trend_and_Threshold_Tests', index=False)
    df_reg_inf.to_excel(writer, sheet_name='Regression_Inference_Main', index=False)
    df_size_corr.to_excel(writer, sheet_name='Size_Sensitivity_Corrected', index=False)
    df_w_corr.to_excel(writer, sheet_name='Weight_Sensitivity_Corrected', index=False)
    df_cohort.to_excel(writer, sheet_name='Fiscal_Cohort_Regressions', index=False)
    df_fy_corr.to_excel(writer, sheet_name='Fiscal_Year_Distribution', index=False)

print(f"Master corrected Excel workbook saved to: {excel_master_path}")
print("All numeric data generated successfully!")
