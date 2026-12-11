# Replication Package: Financing Risk and Financial Constraints among Entrepreneurial Firms

## Dataset
- `India-2022-full-data.dta` (World Bank Enterprise Survey, India 2022).
- Unit of Analysis: Formal private non-agricultural establishments ($N = 9,376$).

## Directory Structure
- `Tables/`: CSV and Excel files containing Tables 1 through 8.
- `Graphs/`: Publication-quality PNG (300 DPI) and vector PDF graphs (Graphs 1 to 10).
- `Code/`: Python and Stata replication scripts.
- `Data_Audit/`: Audit logs and variable coding summaries.
- `Regression_Results/`: Complete statistical regression outputs.
- `Results_Summary.md`: Detailed written empirical results report.

## How to Reproduce
1. In Python:
   ```bash
   python Financing_Risk_Results/Code/run_complete_empirical_package.py
   ```
2. In Stata:
   ```stata
   do Financing_Risk_Results/Code/stata_replication_script.do
   ```
