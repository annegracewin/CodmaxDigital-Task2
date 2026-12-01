# Sales Data Analysis Using Python

**Week 2 Internship Project — Codomax Digital Solutions**

A beginner-friendly sales analytics project that imports CSV data, cleans it with Pandas, calculates business metrics, analyses monthly/product/city sales, and creates Matplotlib charts.

## Features

- Loads and combines all CSV files in `data/`
- Removes duplicate rows and handles missing/invalid values
- Calculates revenue (`Quantity × Unit_Price`)
- Analyses monthly revenue
- Identifies top products by revenue and units sold
- Compares revenue by city
- Calculates total revenue, unique orders, units sold and average order value
- Saves charts, cleaned data, analysis tables and a text report

## Project structure

```text
Sales-Data-Analysis/
├── data/
│   └── sales_data.csv
├── charts/                 # Generated charts appear here
├── output/                 # Generated reports and CSV files appear here
├── main.py
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.9 or newer
- Pandas
- NumPy
- Matplotlib

## Setup and run

1. Download or clone this repository.
2. Open the project folder in VS Code.
3. Open the terminal in that folder.
4. Install the libraries:

```bash
python -m pip install -r requirements.txt
```

5. Run the project:

```bash
python main.py
```

The sample dataset is already included in `data/sales_data.csv`.

## Dataset columns

| Column | Description |
|---|---|
| Order_ID | Unique order identifier |
| Order_Date | Date of the order |
| Product | Product name |
| Category | Product category |
| Quantity | Number of units sold |
| Unit_Price | Price per unit in rupees |
| City | Customer/order city |

The sample dataset intentionally includes a few missing values and duplicate rows so that the data-cleaning steps can be demonstrated.

## Output

After running the program, check:

- `charts/monthly_sales.png`
- `charts/top_products.png`
- `charts/city_sales.png`
- `output/cleaned_sales_data.csv`
- `output/monthly_sales.csv`
- `output/product_performance.csv`
- `output/city_sales.csv`
- `output/business_insights.txt`

## Notes

- Revenue is calculated as quantity multiplied by unit price.
- Average order value is total revenue divided by the number of unique order IDs.
- The sample dataset is fictional and created for learning purposes.
- If you add more CSV files to `data/`, the program combines them before cleaning and analysis.
