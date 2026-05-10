# Business KPI Reporting & Insights System

A portfolio-ready data analytics project that automates KPI reporting from raw business transaction data.

The pipeline validates source data, cleans records, calculates executive KPIs, creates dashboard-ready tables, and exports recurring reporting outputs for stakeholder review.

## Business Problem

Manual KPI reporting is slow, inconsistent, and difficult to repeat. This project simulates a real data analyst workflow where raw sales transactions are converted into clean, reliable, dashboard-ready business insights.

## Key Features

- Automated data validation for missing values, duplicate orders, invalid dates, and negative financial values
- KPI calculation for revenue, gross profit, profit margin, order volume, average order value, return rate, and customer count
- Trend analysis by month, region, product, and sales channel
- Dashboard-ready exports for Power BI, Tableau, or Excel
- SQL scripts for executive reporting, regional analysis, product profitability, and channel performance
- Excel workbook output for stakeholder review

## Tech Stack

- **Python:** pandas, NumPy, openpyxl
- **SQL:** KPI queries, aggregation, trend analysis
- **Analytics:** Excel-ready reporting, Power BI-ready data model
- **Data Quality:** validation checks, duplicate detection, schema checks
- **Business Metrics:** revenue, profit, margin, AOV, return rate, regional performance

## Project Structure

```text
business-kpi-reporting-system/
├── data/
│   ├── raw/
│   │   └── sales_transactions.csv
│   └── processed/
├── docs/
│   ├── data_dictionary.md
│   └── report_summary.md
├── reports/
│   └── business_kpi_report.xlsx
├── sql/
│   └── kpi_queries.sql
├── src/
│   ├── data_validation.py
│   └── kpi_pipeline.py
├── requirements.txt
└── README.md
```

## How to Run

```bash
pip install -r requirements.txt
python src/kpi_pipeline.py
```

## Outputs

```text
data/processed/clean_sales_transactions.csv
data/processed/monthly_kpis.csv
data/processed/region_kpis.csv
data/processed/product_kpis.csv
data/processed/channel_kpis.csv
reports/business_kpi_report.xlsx
```

## Example KPIs

| KPI | Description |
|---|---|
| Total Revenue | Completed transaction revenue |
| Gross Profit | Revenue minus cost |
| Profit Margin | Gross profit divided by revenue |
| Average Order Value | Revenue divided by completed orders |
| Return Rate | Returned orders divided by total orders |
| Customer Count | Unique customers served |
| Monthly Revenue Growth | Month-over-month revenue trend |

## Power BI Dashboard Recommendation

Connect Power BI or Tableau to the files inside `data/processed/`.

Suggested dashboard pages:

1. Executive Overview
2. Regional Performance
3. Product Profitability
4. Channel Analysis
5. Monthly Trend Analysis

## Resume Bullet

Built an automated KPI reporting workflow using **SQL, Python, Excel, and data validation** to track revenue, profit margin, customer activity, and operational performance, producing dashboard-ready outputs for stakeholder review.
