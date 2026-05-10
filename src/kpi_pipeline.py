from pathlib import Path
import pandas as pd
import numpy as np
from data_validation import validate_sales_data

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_PATH = BASE_DIR / "data" / "raw" / "sales_transactions.csv"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
REPORTS_DIR = BASE_DIR / "reports"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
REPORTS_DIR.mkdir(parents=True, exist_ok=True)

def load_data() -> pd.DataFrame:
    df = pd.read_csv(RAW_PATH)
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    df["month"] = df["order_date"].dt.to_period("M").astype(str)
    df["gross_profit"] = df["revenue"] - df["cost"]
    df["is_completed"] = df["status"].eq("Completed")
    df["is_returned"] = df["status"].eq("Returned")
    return df

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.drop_duplicates(subset=["order_id"]).copy()
    df = df.dropna(subset=["order_id", "order_date", "customer_id", "product", "region", "channel"])
    df = df[df["units"] > 0]
    df = df[df["revenue"] >= 0]
    df = df[df["cost"] >= 0]
    return df

def add_margin(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["profit_margin"] = np.where(df["revenue"] > 0, df["gross_profit"] / df["revenue"], 0)
    return df

def summarize_kpis(df: pd.DataFrame, group_cols: list[str]) -> pd.DataFrame:
    grouped = (
        df.groupby(group_cols, dropna=False)
        .agg(
            total_revenue=("revenue", "sum"),
            total_cost=("cost", "sum"),
            gross_profit=("gross_profit", "sum"),
            total_orders=("order_id", "nunique"),
            total_units=("units", "sum"),
            unique_customers=("customer_id", "nunique"),
            returned_orders=("is_returned", "sum"),
        )
        .reset_index()
    )

    grouped["profit_margin"] = np.where(
        grouped["total_revenue"] > 0,
        grouped["gross_profit"] / grouped["total_revenue"],
        0
    )
    grouped["average_order_value"] = np.where(
        grouped["total_orders"] > 0,
        grouped["total_revenue"] / grouped["total_orders"],
        0
    )
    grouped["return_rate"] = np.where(
        grouped["total_orders"] > 0,
        grouped["returned_orders"] / grouped["total_orders"],
        0
    )

    return grouped.round(4)

def main() -> None:
    raw_df = load_data()
    validation_results = validate_sales_data(raw_df)

    clean_df = clean_data(raw_df)
    clean_df = add_margin(clean_df)

    monthly_kpis = summarize_kpis(clean_df, ["month"])
    region_kpis = summarize_kpis(clean_df, ["region"])
    product_kpis = summarize_kpis(clean_df, ["product"])
    channel_kpis = summarize_kpis(clean_df, ["channel"])

    clean_df.to_csv(PROCESSED_DIR / "clean_sales_transactions.csv", index=False)
    monthly_kpis.to_csv(PROCESSED_DIR / "monthly_kpis.csv", index=False)
    region_kpis.to_csv(PROCESSED_DIR / "region_kpis.csv", index=False)
    product_kpis.to_csv(PROCESSED_DIR / "product_kpis.csv", index=False)
    channel_kpis.to_csv(PROCESSED_DIR / "channel_kpis.csv", index=False)

    with pd.ExcelWriter(REPORTS_DIR / "business_kpi_report.xlsx", engine="openpyxl") as writer:
        pd.DataFrame([validation_results]).to_excel(writer, sheet_name="Data Quality", index=False)
        monthly_kpis.to_excel(writer, sheet_name="Monthly KPIs", index=False)
        region_kpis.to_excel(writer, sheet_name="Region KPIs", index=False)
        product_kpis.to_excel(writer, sheet_name="Product KPIs", index=False)
        channel_kpis.to_excel(writer, sheet_name="Channel KPIs", index=False)

    print("KPI pipeline completed successfully.")
    print(f"Processed files saved to: {PROCESSED_DIR}")
    print(f"Excel report saved to: {REPORTS_DIR / 'business_kpi_report.xlsx'}")

if __name__ == "__main__":
    main()
