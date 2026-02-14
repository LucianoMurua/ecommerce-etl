# Ecommerce ETL with Python

## Description
ETL pipeline that processes e-commerce data to generate sales metrics and business insights.

## How to Run
```bash
pip install pandas pyarrow
python etl.py
```

## Data Cleaning Decisions
- **Null Values**: 
Each DataFrame was analyzed to detect missing values.
- df_ecommerce_categories: The parent_category_id column was filled with the default value 0, since approximately 70% of its values were null.
- df_ecommerce_orders: 
  - Null values in promotion_id were filled with 0.
  - Null values in notes were filled with "without note".

- **Duplicates**: All DataFrames were checked for duplicate records using primary key validation.
No duplicates were detected.

- **Data Types**: Data types were reviewed and adjusted to ensure proper aggregations and calculations.
- df_ecommerce_categories: Converted parent_category_id from float64 to int64.
- df_ecommerce_orders: 
  - Converted promotion_id from float64 to int64.
  - Converted order_date from object to datetime64.

## Business Questions Answered
1. Who are the top 5 customers by total spending?
2. What is the best-selling product (by quantity)?
3. How did sales evolve month over month?

## Output Files
- sales_by_customer.csv → Total amount spent and number of orders per customer
- sales_by_month.csv → Total sales aggregated by month
- orders_clean.csv → Cleaned dataset in CSV format
- orders_clean.parquet → Cleaned dataset in optimized Parquet format

## Author
Luciano Murua
February 4, 2026
"""