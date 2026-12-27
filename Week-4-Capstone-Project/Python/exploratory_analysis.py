"""Exploratory data analysis and chart generation."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "Dataset" / "cleaned_dataset.csv", parse_dates=["Date"])
OUT = ROOT / "Screenshots"
OUT.mkdir(exist_ok=True)
print("Shape:", df.shape)
print(df.describe(include="all").to_string())
for dimension in ["Segment", "Country", "Product"]:
    summary = df.groupby(dimension)[["Sales", "Profit"]].sum().sort_values("Sales", ascending=False)
    print(f"\\n{dimension} performance\\n", summary)
monthly = df.groupby("Date", as_index=False)["Sales"].sum().sort_values("Date")
plt.figure(figsize=(10,5))
plt.plot(monthly["Date"], monthly["Sales"], marker="o")
plt.title("Monthly Sales Trend"); plt.xlabel("Month"); plt.ylabel("Sales")
plt.xticks(rotation=35); plt.tight_layout()
plt.savefig(OUT / "monthly_sales_trend.png", dpi=160)
