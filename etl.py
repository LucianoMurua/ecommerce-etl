# ==========================
# STEP 1: LOAD AND EXPLORATION
# ==========================

from pathlib import Path
import pandas as pd
import os

# Base project path
BASE_DIR = Path(__file__).resolve().parent

# Data folder
DATA_DIR = BASE_DIR / "data"

df_ecommerce_brands = pd.read_csv(DATA_DIR / "ecommerce_brands.csv")
df_ecommerce_categories = pd.read_csv(DATA_DIR / "ecommerce_categories.csv")
df_ecommerce_customers = pd.read_csv(DATA_DIR / "ecommerce_customers.csv")
df_ecommerce_inventory = pd.read_csv(DATA_DIR / "ecommerce_inventory.csv")
df_ecommerce_order_items = pd.read_csv(DATA_DIR / "ecommerce_order_items.csv")
df_ecommerce_orders = pd.read_csv(DATA_DIR / "ecommerce_orders.csv")
df_ecommerce_products = pd.read_csv(DATA_DIR / "ecommerce_products.csv")
df_ecommerce_promotions = pd.read_csv(DATA_DIR / "ecommerce_promotions.csv")
df_ecommerce_reviews = pd.read_csv(DATA_DIR / "ecommerce_reviews.csv")
df_ecommerce_suppliers = pd.read_csv(DATA_DIR / "ecommerce_suppliers.csv")
df_ecommerce_warehouses = pd.read_csv(DATA_DIR / "ecommerce_warehouses.csv")

# ecommerce_brands.csv
# print("Results of info() method:")
# df_ecommerce_brands.info() No null values

# ecommerce_categories.csv
# print("Results of info() method:")
# df_ecommerce_categories.info()

# ecommerce_customers.csv
# print("Results of info() method:")
# df_ecommerce_customers.info() No null values

# SUMMARY
# DataFrames containing null values:
#   df_ecommerce_categories
#   df_ecommerce_orders

# ==========================
# STEP 4 - NULL VALUE HANDLING
# ==========================

# ecommerce_categories.csv
# Contains null values in parent_category_id column
print("\n Null values per column in df_ecommerce_categories (initial check):")
print(df_ecommerce_categories.isna().sum())

# Fill with default value 0 since 70% of the column values are null
df_ecommerce_categories['parent_category_id'] = df_ecommerce_categories['parent_category_id'].fillna(0)

print("\n Null values per column in df_ecommerce_categories after filling 'parent_category_id':")
print(df_ecommerce_categories.isna().sum())


# ecommerce_orders.csv
# Contains null values in: promotion_id and notes
print("\n Null values per column in df_ecommerce_orders (initial check):")
print(df_ecommerce_orders.isna().sum())
print(df_ecommerce_orders.head())

df_ecommerce_orders['promotion_id'] = df_ecommerce_orders['promotion_id'].fillna(0).astype(int)
df_ecommerce_orders['notes'] = df_ecommerce_orders['notes'].fillna('without note')

print("\n Null values per column in df_ecommerce_orders after filling 'promotion_id' and 'notes':")
print(df_ecommerce_orders.isna().sum())
print(df_ecommerce_orders.head())
# No duplicates in primary key

# ==========================
# STEP 5 - DUPLICATE HANDLING
# ==========================

# No duplicates found in primary keys across all tables

# ==========================
# STEP 6 - DATA TYPE HANDLING
# ==========================

# ecommerce_categories.csv
print("\n Results of info() method for df_ecommerce_categories (initial check):")
df_ecommerce_categories.info()
print(df_ecommerce_categories.head(10))

# Convert data type from float to int
df_ecommerce_categories['parent_category_id'] = df_ecommerce_categories['parent_category_id'].astype(int)

print("\n Results of info() method for df_ecommerce_categories after converting 'parent_category_id':")
df_ecommerce_categories.info()
print(df_ecommerce_categories.head(10))


# ecommerce_orders.csv
print("\n Results of info() method for df_ecommerce_orders (initial check):")
df_ecommerce_orders.info()
print(df_ecommerce_orders.head(10))

# Convert promotion_id from float to int
df_ecommerce_orders['promotion_id'] = df_ecommerce_orders['promotion_id'].astype(int)

# Convert order_date from object to datetime
df_ecommerce_orders['order_date'] = pd.to_datetime(df_ecommerce_orders['order_date'], errors='coerce')

print("\n Results of info() method for df_ecommerce_orders after converting 'promotion_id' and 'order_date':")
df_ecommerce_orders.info()
print(df_ecommerce_orders.head(10))

# ==========================
# STEP 7 - BUSINESS QUESTIONS
# ==========================

# 1. What are the top 5 customers by total spending?
# Group by customer_id and sum total_amount
customer_sales = df_ecommerce_orders.groupby('customer_id').agg({
    'total_amount': 'sum',
    'order_id': 'count'
}).rename(columns={
    'total_amount': 'total_spent',
    'order_id': 'total_orders'
})

customer_sales = customer_sales.sort_values('total_spent', ascending=False)

print('\n Top 5 customers:')
print(customer_sales.head())


# 2. What is the best-selling product (by quantity)?
# Group by product_id and sum quantity
best_selling_products = df_ecommerce_order_items.groupby('product_id')['quantity'].sum().sort_values(ascending=False)

print(f"\n Best-selling product: ID {best_selling_products.idxmax()} ({best_selling_products.max()} units)")


# 3. How did sales evolve month over month?
# Group by month and sum total_amount
df_ecommerce_orders['month'] = df_ecommerce_orders['order_date'].dt.to_period('M')

monthly_sales = df_ecommerce_orders.groupby('month')['total_amount'].sum().reset_index()
monthly_sales.columns = ['month', 'total_sales']

print("\n Monthly sales:")
print(monthly_sales)


# ==========================
# STEP 8 - EXPORT TO CSV
# ==========================

BASE_DIR = Path(__file__).resolve().parent

OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

customer_sales_path = OUTPUT_DIR / "sales_by_customer.csv"
monthly_sales_path = OUTPUT_DIR / "sales_by_month.csv"
orders_csv_path = OUTPUT_DIR / "orders_clean.csv"

customer_sales.to_csv(customer_sales_path, index=False)
monthly_sales.to_csv(monthly_sales_path, index=False)
df_ecommerce_orders.to_csv(orders_csv_path, index=False)

print("CSV files saved in 'output/' folder")


# ==========================
# STEP 9 - EXPORT TO PARQUET
# ==========================

orders_parquet_path = OUTPUT_DIR / "orders_clean.parquet"

df_ecommerce_orders.to_parquet(orders_parquet_path, index=False)

csv_size = os.path.getsize(orders_csv_path) / 1024
parquet_size = os.path.getsize(orders_parquet_path) / 1024

print(f"CSV size: {csv_size:.1f} KB")
print(f"Parquet size: {parquet_size:.1f} KB")
print(f"Parquet is {csv_size/parquet_size:.1f}x smaller")