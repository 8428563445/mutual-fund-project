import pandas as pd

fund_master = pd.read_csv("data/raw/01_fund_master.csv")

print(fund_master.head())
print(fund_master.columns)
print(fund_master.shape)
print(fund_master.info())

print(fund_master.columns.tolist())

print(fund_master["fund_house"].unique())

print(fund_master["category"].unique())

print(fund_master["sub_category"].unique())

print(fund_master["risk_category"].value_counts())
