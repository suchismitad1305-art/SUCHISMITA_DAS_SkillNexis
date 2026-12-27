"""Week 4 Capstone: clean and summarize the supplied sales dataset."""
from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "Dataset" / "original_dataset.csv"
OUT = ROOT / "Dataset"

df = pd.read_csv(INPUT)
df.columns = [c.strip() for c in df.columns]
for col in ["Segment", "Country", "Product", "Discount Band", "Month Name"]:
    df[col] = df[col].astype("string").str.strip()
df["Discount Band"] = df["Discount Band"].fillna("Not Specified")
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
numeric = ["Units Sold", "Manufacturing Price", "Sale Price", "Gross Sales",
           "Discounts", "Sales", "COGS", "Profit", "Month Number", "Year"]
for col in numeric:
    df[col] = pd.to_numeric(df[col], errors="coerce")
df = df.drop_duplicates()
df["Profit Margin"] = np.where(df["Sales"] != 0, df["Profit"] / df["Sales"], np.nan)
df["Discount Rate"] = np.where(df["Gross Sales"] != 0, df["Discounts"] / df["Gross Sales"], np.nan)
df["Year-Month"] = df["Date"].dt.to_period("M").astype(str)
df.to_csv(OUT / "cleaned_dataset.csv", index=False)
print("Rows:", len(df))
print("Missing values after treatment:", int(df.isna().sum().sum()))
print(df.groupby("Segment")[["Sales", "Profit"]].sum().sort_values("Sales", ascending=False))
