"""
Week 3 - Python & Data Wrangling
Dataset: workout/activity records
Run: python Scripts/data_cleaning.py
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "Dataset" / "raw_dataset.csv"
OUT = ROOT / "Dataset" / "cleaned_dataset.csv"
PLOT_DIR = ROOT / "Visualizations"
RESULTS = ROOT / "Results"
PLOT_DIR.mkdir(exist_ok=True)
RESULTS.mkdir(exist_ok=True)

df = pd.read_csv(INPUT)
initial_rows = len(df)

# 1. Standardize date strings: remove extra quotes and whitespace.
date_text = df["Date"].astype("string").str.strip().str.strip("'").str.strip('"')
# Handle the compact YYYYMMDD value separately; parse the remaining dates normally.
compact = date_text.str.fullmatch(r"\d{8}", na=False)
parsed_dates = pd.Series(pd.NaT, index=df.index, dtype="datetime64[ns]")
parsed_dates.loc[compact] = pd.to_datetime(date_text.loc[compact], format="%Y%m%d", errors="coerce")
parsed_dates.loc[~compact] = pd.to_datetime(date_text.loc[~compact], errors="coerce")
df["Date"] = parsed_dates

# 2. Remove exact duplicate records.
duplicates_removed = int(df.duplicated().sum())
df = df.drop_duplicates().copy()

# 3. Missing date cannot be reliably inferred, so exclude that row.
missing_date_rows_removed = int(df["Date"].isna().sum())
df = df.dropna(subset=["Date"]).copy()

# 4. Impute missing Calories using the median of available values.
calories_missing_filled = int(df["Calories"].isna().sum())
calories_median = float(df["Calories"].median())
df["Calories"] = df["Calories"].fillna(calories_median)

# 5. Add derived columns.
df["Month"] = df["Date"].dt.strftime("%Y-%m")
df["Calories_per_Minute"] = (df["Calories"] / df["Duration"]).round(2)
df["Workout_Intensity"] = pd.cut(
    df["Pulse"], bins=[-float("inf"), 99, 119, float("inf")],
    labels=["Low", "Moderate", "High"]
)

# 6. Flag suspicious values for review; do not alter original measurements.
df["Duration_Anomaly"] = df["Duration"] > 180
df["Pulse_Maxpulse_Check"] = df["Pulse"] > df["Maxpulse"]

# 7. Save cleaned data and a compact cleaning log.
df = df.sort_values("Date").reset_index(drop=True)
df.to_csv(OUT, index=False, date_format="%Y-%m-%d")

log = pd.DataFrame([
    ["Original rows", initial_rows],
    ["Exact duplicate rows removed", duplicates_removed],
    ["Rows removed due to missing/unparseable Date", missing_date_rows_removed],
    ["Missing Calories filled with median", calories_missing_filled],
    ["Final cleaned rows", len(df)],
    ["Median Calories used", round(calories_median, 2)],
    ["Duration anomaly flags", int(df["Duration_Anomaly"].sum())],
    ["Pulse > Maxpulse flags", int(df["Pulse_Maxpulse_Check"].sum())],
], columns=["Cleaning step", "Result"])
log.to_csv(RESULTS / "cleaning_summary.csv", index=False)

# 8. Visualizations.
sns.set_theme(style="whitegrid")
plt.figure(figsize=(8, 5))
df["Calories"].plot(kind="hist", bins=10, edgecolor="black")
plt.title("Distribution of Calories")
plt.xlabel("Calories")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(PLOT_DIR / "calories_distribution.png", dpi=160)
plt.close()

plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="Duration", y="Calories", hue="Workout_Intensity")
plt.title("Workout Duration vs Calories")
plt.tight_layout()
plt.savefig(PLOT_DIR / "duration_vs_calories.png", dpi=160)
plt.close()

plt.figure(figsize=(7, 5))
sns.heatmap(df[["Duration", "Pulse", "Maxpulse", "Calories", "Calories_per_Minute"]].corr(),
            annot=True, cmap="Blues", fmt=".2f")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig(PLOT_DIR / "correlation_heatmap.png", dpi=160)
plt.close()

print(log.to_string(index=False))
print(f"\\nCleaned dataset saved to: {OUT}")
