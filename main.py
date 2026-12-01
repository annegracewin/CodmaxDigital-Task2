"""
Sales Data Analysis Using Python
Week 2 Internship Project

Analyses sales data from CSV files using Pandas, NumPy and Matplotlib.
Run: python main.py
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
CHARTS_DIR = BASE_DIR / "charts"
OUTPUT_DIR = BASE_DIR / "output"

REQUIRED_COLUMNS = {
    "Order_ID", "Order_Date", "Product", "Category",
    "Quantity", "Unit_Price", "City"
}


def load_sales_data():
    """Load and combine all CSV files found in the data folder."""
    csv_files = sorted(DATA_DIR.glob("*.csv"))

    if not csv_files:
        raise FileNotFoundError(
            f"No CSV files found in {DATA_DIR}. Add sales_data.csv to the data folder."
        )

    frames = []
    for file_path in csv_files:
        print(f"Loading: {file_path.name}")
        frames.append(pd.read_csv(file_path))

    # Combine multiple CSV files when present.
    data = pd.concat(frames, ignore_index=True)
    return data


def clean_sales_data(data):
    """Validate columns, clean missing/invalid values and calculate revenue."""
    missing_columns = REQUIRED_COLUMNS - set(data.columns)
    if missing_columns:
        raise ValueError(
            "The dataset is missing these required columns: "
            + ", ".join(sorted(missing_columns))
        )

    cleaned = data.copy()

    # Remove duplicate order lines.
    cleaned = cleaned.drop_duplicates()

    # Convert columns to appropriate data types.
    cleaned["Order_Date"] = pd.to_datetime(
        cleaned["Order_Date"], errors="coerce"
    )
    numeric_columns = ["Quantity", "Unit_Price"]
    for column in numeric_columns:
        cleaned[column] = pd.to_numeric(cleaned[column], errors="coerce")

    # Remove rows with essential missing values.
    essential_columns = [
        "Order_ID", "Order_Date", "Product", "Category",
        "Quantity", "Unit_Price", "City"
    ]
    cleaned = cleaned.dropna(subset=essential_columns)

    # Keep only valid positive quantities and non-negative prices.
    cleaned = cleaned[
        (cleaned["Quantity"] > 0) &
        (cleaned["Unit_Price"] >= 0)
    ].copy()

    cleaned["Quantity"] = cleaned["Quantity"].astype(int)
    cleaned["Revenue"] = cleaned["Quantity"] * cleaned["Unit_Price"]
    cleaned["Month"] = cleaned["Order_Date"].dt.to_period("M").astype(str)

    return cleaned


def print_summary(data):
    """Print key business metrics and analysis tables."""
    # NumPy is used for efficient numerical calculations.
    total_revenue = float(np.sum(data["Revenue"].to_numpy()))
    total_orders = data["Order_ID"].nunique()
    total_units = int(np.sum(data["Quantity"].to_numpy()))
    average_order_value = float(np.divide(total_revenue, total_orders)) if total_orders else 0

    monthly_sales = data.groupby("Month")["Revenue"].sum().sort_index()
    product_sales = (
        data.groupby("Product")
        .agg(Units_Sold=("Quantity", "sum"), Revenue=("Revenue", "sum"))
        .sort_values("Revenue", ascending=False)
    )
    city_sales = (
        data.groupby("City")["Revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    print("\n" + "=" * 62)
    print("                 SALES PERFORMANCE SUMMARY")
    print("=" * 62)
    print(f"Total revenue       : Rs. {total_revenue:,.2f}")
    print(f"Unique orders       : {total_orders:,}")
    print(f"Units sold          : {total_units:,}")
    print(f"Average order value : Rs. {average_order_value:,.2f}")

    print("\nMONTHLY SALES")
    print("-" * 62)
    print(monthly_sales.to_string())

    print("\nTOP 10 PRODUCTS BY REVENUE")
    print("-" * 62)
    print(product_sales.head(10).to_string())

    print("\nSALES BY CITY")
    print("-" * 62)
    print(city_sales.to_string())

    return monthly_sales, product_sales, city_sales, {
        "total_revenue": total_revenue,
        "total_orders": total_orders,
        "total_units": total_units,
        "average_order_value": average_order_value,
    }


def create_charts(monthly_sales, product_sales, city_sales):
    """Create and save the required Matplotlib charts."""
    CHARTS_DIR.mkdir(exist_ok=True)

    # 1. Monthly sales trend
    plt.figure(figsize=(10, 5))
    monthly_sales.plot(kind="line", marker="o")
    plt.title("Monthly Sales Revenue")
    plt.xlabel("Month")
    plt.ylabel("Revenue (Rs.)")
    plt.xticks(rotation=45)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "monthly_sales.png", dpi=150)
    plt.close()

    # 2. Top-selling products by revenue
    top_products = product_sales.head(10).sort_values("Revenue")
    plt.figure(figsize=(10, 6))
    plt.barh(top_products.index, top_products["Revenue"])
    plt.title("Top 10 Products by Revenue")
    plt.xlabel("Revenue (Rs.)")
    plt.ylabel("Product")
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "top_products.png", dpi=150)
    plt.close()

    # 3. Sales by city
    city_plot = city_sales.sort_values(ascending=False)
    plt.figure(figsize=(9, 5))
    plt.bar(city_plot.index, city_plot.values)
    plt.title("Sales Revenue by City")
    plt.xlabel("City")
    plt.ylabel("Revenue (Rs.)")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "city_sales.png", dpi=150)
    plt.close()

    print("\nCharts saved in the 'charts' folder.")


def save_outputs(data, metrics, monthly_sales, product_sales, city_sales):
    """Save cleaned data, analysis tables and a short text report."""
    OUTPUT_DIR.mkdir(exist_ok=True)

    data.to_csv(OUTPUT_DIR / "cleaned_sales_data.csv", index=False)
    monthly_sales.rename("Revenue").to_csv(OUTPUT_DIR / "monthly_sales.csv")
    product_sales.to_csv(OUTPUT_DIR / "product_performance.csv")
    city_sales.rename("Revenue").to_csv(OUTPUT_DIR / "city_sales.csv")

    top_product = product_sales.index[0] if not product_sales.empty else "N/A"
    top_city = city_sales.index[0] if not city_sales.empty else "N/A"

    report = f"""SALES DATA ANALYSIS REPORT
=========================

Total revenue: Rs. {metrics['total_revenue']:,.2f}
Unique orders: {metrics['total_orders']:,}
Units sold: {metrics['total_units']:,}
Average order value: Rs. {metrics['average_order_value']:,.2f}

Top product by revenue: {top_product}
Top city by revenue: {top_city}

Generated by the Sales Data Analysis Python project.
"""
    (OUTPUT_DIR / "business_insights.txt").write_text(report, encoding="utf-8")
    print("Analysis files saved in the 'output' folder.")


def main():
    print("=" * 62)
    print("             SALES DATA ANALYSIS USING PYTHON")
    print("=" * 62)

    try:
        raw_data = load_sales_data()
        print(f"\nRows loaded: {len(raw_data):,}")

        cleaned_data = clean_sales_data(raw_data)
        print(f"Rows after cleaning: {len(cleaned_data):,}")

        if cleaned_data.empty:
            print("No valid sales records are available after cleaning.")
            return

        monthly_sales, product_sales, city_sales, metrics = print_summary(
            cleaned_data
        )
        create_charts(monthly_sales, product_sales, city_sales)
        save_outputs(
            cleaned_data, metrics, monthly_sales, product_sales, city_sales
        )

        print("\nAnalysis completed successfully.")

    except (FileNotFoundError, ValueError, pd.errors.ParserError) as error:
        print(f"\nError: {error}")
        print("Check that your CSV file is inside the 'data' folder and "
              "contains the required columns.")


if __name__ == "__main__":
    main()
