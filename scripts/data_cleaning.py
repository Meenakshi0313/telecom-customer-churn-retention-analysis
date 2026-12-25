"""
Telecom Customer Churn - Data Cleaning Pipeline
Input:  data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv
Output: data/processed/Clean_Telco_Customer_Churn.csv
Steps:  Coerce TotalCharges to numeric (filling blanks with 0) and bucket tenure into Tenure_Group.
"""

import pandas as pd

# 1. Load raw dataset
df = pd.read_csv("data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv")

# 2. Fix TotalCharges text trap (blank strings -> NaN -> 0)
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce").fillna(0)

# 3. Create Tenure Groups
def categorize_tenure(months):
    if months <= 12:
        return "0-1 Year"
    elif months <= 24:
        return "1-2 Years"
    elif months <= 48:
        return "2-4 Years"
    else:
        return "4+ Years"

df["Tenure_Group"] = df["tenure"].apply(categorize_tenure)

# 4. Export clean dataset
df.to_csv("data/processed/Clean_Telco_Customer_Churn.csv", index=False)
print(f"Data cleaned successfully! Exported {len(df):,} rows to data/processed/Clean_Telco_Customer_Churn.csv")
