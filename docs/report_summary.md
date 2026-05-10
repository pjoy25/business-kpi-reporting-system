# KPI Report Summary

This project creates a recurring business KPI report from raw transaction data.

## Core Reporting Outputs

- Monthly KPI trend table
- Region performance table
- Product profitability table
- Channel performance table
- Excel workbook for stakeholder review

## Suggested Power BI Measures

```DAX
Total Revenue = SUM(clean_sales_transactions[revenue])

Gross Profit = SUM(clean_sales_transactions[gross_profit])

Profit Margin = DIVIDE([Gross Profit], [Total Revenue])

Average Order Value = DIVIDE([Total Revenue], DISTINCTCOUNT(clean_sales_transactions[order_id]))

Return Rate =
DIVIDE(
    CALCULATE(DISTINCTCOUNT(clean_sales_transactions[order_id]), clean_sales_transactions[status] = "Returned"),
    DISTINCTCOUNT(clean_sales_transactions[order_id])
)
```
