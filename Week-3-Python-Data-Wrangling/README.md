# Week 3 – Python & Data Wrangling

## Project overview
This project completes the Week 3 Data Analyst Course assignment using the supplied `data.csv` workout/activity dataset. It demonstrates Python scripting, Pandas data cleaning and transformation, and introductory Matplotlib/Seaborn visualization.

## Objectives
- Read a CSV file with Pandas.
- Inspect data types, missing values, duplicates, and summary statistics.
- Standardize inconsistent date values.
- Remove exact duplicate records.
- Handle missing values.
- Filter rows and create new analytical columns.
- Visualize the cleaned data with Matplotlib and Seaborn.

## Dataset
The raw dataset contains 32 records and 5 columns:
`Duration`, `Date`, `Pulse`, `Maxpulse`, and `Calories`.

## Data cleaning decisions
1. Removed surrounding quote characters and whitespace from date values.
2. Parsed both slash-separated dates and the compact `YYYYMMDD` date.
3. Removed the exact duplicate record.
4. Removed the record with a missing date because its date cannot be reliably inferred.
5. Filled missing `Calories` values using the median of available Calories after duplicate/date filtering.
6. Created `Month`, `Calories_per_Minute`, and `Workout_Intensity`.
7. Added `Duration_Anomaly` and `Pulse_Maxpulse_Check` flags. Suspicious measurements are flagged, not silently modified.

## Repository structure
```text
Week-3-Python-Data-Wrangling/
├── Dataset/
│   ├── raw_dataset.csv
│   └── cleaned_dataset.csv
├── Notebooks/
│   └── Data_Cleaning_Analysis.ipynb
├── Scripts/
│   └── data_cleaning.py
├── Visualizations/
│   ├── calories_distribution.png
│   ├── duration_vs_calories.png
│   └── correlation_heatmap.png
├── Results/
│   └── cleaning_summary.csv
├── README.md
└── requirements.txt
```

## How to run
```bash
pip install -r requirements.txt
python Scripts/data_cleaning.py
```
Or open `Notebooks/Data_Cleaning_Analysis.ipynb` in Jupyter Notebook/JupyterLab and run the cells.

## Key outputs
- `Dataset/cleaned_dataset.csv`: cleaned and enriched data.
- `Results/cleaning_summary.csv`: audit summary of the cleaning steps.
- `Visualizations/`: generated charts.

## Tools used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook

## Notes
This is a small sample dataset. Anomaly flags are review indicators, not proof that a measurement is incorrect. The project retains flagged values to keep the cleaning process transparent.
