# Week 4 Capstone – End-to-End Business Performance Analysis

## Project Overview
This project completes the Week 4 Data Analyst assignment: clean and explore a dataset in Python, analyze it using SQL/Pandas, visualize results in Excel and a BI tool, and present findings and recommendations.

## Dataset
- Source: assigned Week 4 sample sales dataset supplied for this project.
- Rows: 700
- Source columns: 16
- Date range: 2013-09-01 to 2014-12-01
- Dimensions: Segment, Country, Product, Discount Band, Date
- Measures: Units Sold, Manufacturing Price, Sale Price, Gross Sales, Discounts, Sales, COGS, Profit

## Key Results
| KPI | Result |
|---|---:|
| Total Sales | 118,726,350.26 |
| Total Profit | 16,893,702.26 |
| Profit Margin | 14.23% |
| Units Sold | 1,125,806 |
| Gross Sales | 127,931,598.50 |
| Discounts | 9,205,248.24 |

## Important Findings
- Government is the largest segment by sales and profit.
- Enterprise is loss-making overall; its profitability should be investigated.
- The United States of America has the highest sales by country; France has the highest total profit.
- Paseo leads products by sales and profit.
- 53 Discount Band values were missing and were retained under `Not Specified`.
- No exact duplicate rows were found.
- 2013 is a partial year (data starts in September), so compare yearly totals with caution.

## Repository Structure
```text
Dataset/       Original and cleaned CSV/XLSX data
Python/        Cleaning and EDA scripts plus Jupyter notebook
SQL/           SQLite-compatible analysis queries and database
Excel/         Analysis workbook with dashboard and summaries
PowerBI/       DAX measures and Power BI build instructions
Reports/       Stakeholder report and one-page dashboard PDF
Screenshots/   Chart images used in the report
```

## How to Reproduce
1. Install Python 3.10+ and packages: `pandas`, `numpy`, `matplotlib`, `openpyxl`, `jupyter`.
2. Run `python Python/data_cleaning.py`.
3. Run `python Python/exploratory_analysis.py`.
4. Open `SQL/business_analysis.db` with SQLite and execute `SQL/analysis_queries.sql`.
5. Open `Excel/Business_Performance_Analysis.xlsx` to review the dashboard and supporting summaries.
6. For Power BI, import `Dataset/cleaned_dataset.csv`, then follow `PowerBI/README_PowerBI.md` and create measures from `PowerBI/DAX_measures.dax`.

## Power BI Note
A native `.pbix` file must be saved from Power BI Desktop. This repository includes the prepared data, DAX measures and exact dashboard build guide, but does not misrepresent a non-Power-BI file as a `.pbix`.

## Business Recommendations
1. Investigate Enterprise losses through pricing, discounts and cost-to-serve analysis.
2. Protect and learn from Government segment performance.
3. Monitor product profitability and margin, not only sales.
4. Compare country profit alongside revenue.
5. Improve completeness of Discount Band capture.

## Limitations
Currency is not specified in the supplied dataset. Customer-level analysis is not possible because there is no customer identifier. Year totals are not directly comparable because 2013 is partial.

## Author
Prepared as a Week 4 Data Analyst Capstone Project.


## Power BI Dashboard Deliverables
- Explanation report: `Reports/PowerBI_Dashboard_Explanation_Report.pdf`
- Dashboard layout preview: `Screenshots/powerbi_dashboard_design.png`
- DAX measures: `PowerBI/DAX_measures.dax`
- Theme: `PowerBI/PowerBI_theme.json`
- Build instructions: `PowerBI/README_PowerBI.md`
