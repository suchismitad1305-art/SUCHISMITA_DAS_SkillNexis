# Power BI Dashboard – Build and Publish Instructions

## 1. Load the prepared data
1. Open Power BI Desktop.
2. Select **Home → Get data → Text/CSV**.
3. Select `Dataset/cleaned_dataset.csv`.
4. In Power Query, verify `Date` is Date; `Year` and `Month Number` are Whole Number; sales/profit/cost columns are Decimal Number.
5. Select **Close & Apply**.
6. In the Fields pane, rename the imported table to `sales_data`.

## 2. Add measures
Open **Modeling → New measure** and add each measure from `DAX_measures.dax` separately. Use percentage formatting for `Profit Margin %` and `Discount Rate %`.

## 3. Build the report page
Use a 16:9 report canvas with a light grey background. Follow `../Screenshots/powerbi_dashboard_design.png` as the layout reference.

- Top row: Card visuals for Total Sales, Total Profit, Profit Margin %, Total Units Sold.
- Middle left: Clustered column chart; Axis = Segment; Values = Total Sales.
- Middle right: Line chart; X-axis = Date (Month); Y-axis = Total Sales.
- Bottom left: Bar chart; Y-axis = Product; X-axis = Total Profit.
- Bottom right: Bar chart; Y-axis = Country; X-axis = Total Sales.

## 4. Add interactive filters
Add slicers for Year, Country, Segment, Product and Discount Band. Use dropdown slicers where space is limited. Confirm each slicer filters all charts.

## 5. Save
Save the report as `PowerBI/business_performance_dashboard.pbix`. The PBIX must be created and saved in Power BI Desktop; it cannot be generated or truthfully represented as a PBIX by this Python workflow.

## 6. Validate
- Compare the Total Sales, Total Profit, Profit Margin and Units Sold cards with the values in the project report.
- Test each slicer.
- Check the Enterprise segment's negative profitability is visible.
- Save a screenshot of the completed Power BI report to `Screenshots/powerbi_dashboard.png`.

## Important
The repository currently contains the cleaned data, DAX measures, theme JSON, layout reference image and this exact build guide. A native PBIX is a Power BI Desktop output and is not included until saved from that application.
