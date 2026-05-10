import pandas as pd

REQUIRED_COLUMNS = {
    "order_id", "order_date", "customer_id", "product", "region",
    "channel", "sales_rep", "units", "revenue", "cost", "status"
}

VALID_STATUSES = {"Completed", "Returned", "Cancelled"}

def validate_sales_data(df: pd.DataFrame) -> dict:
    """Run data quality checks for the sales transaction dataset."""
    results = {}

    missing_columns = REQUIRED_COLUMNS - set(df.columns)
    results["missing_columns"] = sorted(list(missing_columns))

    results["duplicate_order_ids"] = int(df["order_id"].duplicated().sum()) if "order_id" in df.columns else None
    results["missing_values"] = df.isna().sum().to_dict()

    if "order_date" in df.columns:
        parsed_dates = pd.to_datetime(df["order_date"], errors="coerce")
        results["invalid_dates"] = int(parsed_dates.isna().sum())
    else:
        results["invalid_dates"] = None

    for col in ["units", "revenue", "cost"]:
        if col in df.columns:
            results[f"negative_{col}"] = int((df[col] < 0).sum())
        else:
            results[f"negative_{col}"] = None

    if "status" in df.columns:
        results["invalid_status_count"] = int((~df["status"].isin(VALID_STATUSES)).sum())
    else:
        results["invalid_status_count"] = None

    results["passed"] = (
        len(results["missing_columns"]) == 0
        and results["duplicate_order_ids"] == 0
        and results["invalid_dates"] == 0
        and results["invalid_status_count"] == 0
    )

    return results
