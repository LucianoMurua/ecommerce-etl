# Paso 3 - CARGA Y EXPLORACION DE DATOS

import pandas as pd
import os

df_ecommerce_brands = pd.read_csv('C:/Users/lucia/OneDrive/Escritorio/Data Engineering Academy/mi-primer-etl/data/ecommerce_brands.csv')
df_ecommerce_categories = pd.read_csv('C:/Users/lucia/OneDrive/Escritorio/Data Engineering Academy/mi-primer-etl/data/ecommerce_categories.csv')
df_ecommerce_customers = pd.read_csv('C:/Users/lucia/OneDrive/Escritorio/Data Engineering Academy/mi-primer-etl/data/ecommerce_customers.csv')
df_ecommerce_inventory = pd.read_csv('C:/Users/lucia/OneDrive/Escritorio/Data Engineering Academy/mi-primer-etl/data/ecommerce_inventory.csv')
df_ecommerce_order_items = pd.read_csv('C:/Users/lucia/OneDrive/Escritorio/Data Engineering Academy/mi-primer-etl/data/ecommerce_order_items.csv')
df_ecommerce_orders = pd.read_csv('C:/Users/lucia/OneDrive/Escritorio/Data Engineering Academy/mi-primer-etl/data/ecommerce_orders.csv')
df_ecommerce_products = pd.read_csv('C:/Users/lucia/OneDrive/Escritorio/Data Engineering Academy/mi-primer-etl/data/ecommerce_products.csv')
df_ecommerce_promotions = pd.read_csv('C:/Users/lucia/OneDrive/Escritorio/Data Engineering Academy/mi-primer-etl/data/ecommerce_promotions.csv')
df_ecommerce_reviews = pd.read_csv('C:/Users/lucia/OneDrive/Escritorio/Data Engineering Academy/mi-primer-etl/data/ecommerce_reviews.csv')
df_ecommerce_suppliers = pd.read_csv('C:/Users/lucia/OneDrive/Escritorio/Data Engineering Academy/mi-primer-etl/data/ecommerce_suppliers.csv')
df_ecommerce_warehouses = pd.read_csv('C:/Users/lucia/OneDrive/Escritorio/Data Engineering Academy/mi-primer-etl/data/ecommerce_warehouses.csv')

# ecommerce_brands.csv
# print("Resultados del metodo info(): ")
# df_ecommerce_brands.info() No tiene nulos

# ecommerce_categories.csv
# print("Resultados del metodo info():")
# df_ecommerce_categories.info() 

# ecommerce_customers.csv
# print("Resultados del metodo info():")
# df_ecommerce_customers.info() No tiene nulos

# ecommerce_inventory.csv
# print("Resultados del metodo info():")
# df_ecommerce_inventory.info() No tiene nulos

# ecommerce_order_items.csv
# print("Resultados del metodo info():")
# df_ecommerce_order_items.info() No tiene nulos

# ecommerce_orders.csv
# print("Resultados del metodo info():")
# df_ecommerce_orders.info() 

# ecommerce_products.csv
# print("Resultados del metodo info():")
# df_ecommerce_products.info() No tiene nulos

# ecommerce_promotions.csv
# print("Resultados del metodo info():")
# df_ecommerce_promotions.info() No tiene nulos

# ecommerce_reviews.csv
# print("Resultados del metodo info():")
# df_ecommerce_reviews.info() No tiene nulos

# ecommerce_suppliers.csv
# print("Resultados del metodo info():")
# df_ecommerce_suppliers.info() No tiene nulos

# ecommerce_warehouses.csv
# print("Resultados del metodo info():")
# df_ecommerce_warehouses.info() No tiene nulos

# Resumen
# Dataframes con nulos: 
#   df_ecommerce_categories
#   ecommerce_orders


# PASO 4 - TRATAMIENTO DE NULOS

# ecommerce_categories.csv
# Tiene nulos en la columna parent_category_id
print("\n Nulos por columna en df_ecommerce_categories (primera aproximación):")
print(df_ecommerce_categories.isna().sum()) 

# Relleno con valor por defecto cero (0), ya que el 70% de los valores de esa columna son nulos
df_ecommerce_categories['parent_category_id'] = df_ecommerce_categories['parent_category_id'].fillna(0)
print("\n Nulos por columna en df_ecommerce_categories luego de rellenar 'parent_category_id':")
print(df_ecommerce_categories.isna().sum()) 


# ecommerce_ordes.csv
# Tiene nulos en: promotion_id y notes
print("\n Nulos por columna en df_ecommerce_orders (primera aproximación):")
print(df_ecommerce_orders.isna().sum())
print(df_ecommerce_orders.head())
df_ecommerce_orders['promotion_id'] = df_ecommerce_orders['promotion_id'].fillna(0).astype(int)
df_ecommerce_orders['notes'] = df_ecommerce_orders['notes'].fillna('without note')
print("\n Nulos por columna en df_ecommerce_categories luego de rellenar 'promotion_id' y 'notes':")
print(df_ecommerce_orders.isna().sum())
print(df_ecommerce_orders.head()) 
# No hay duplicados en PK


# PASO 5 - TRATAMIENTO DE DUPLICADOS

# ecommerce_brands.csv
# print("Resultados del metodo duplicated().sum(): ")
# print(df_ecommerce_brands.duplicated(subset=['brand_id']).sum()) No hay duplicados en PK

# ecommerce_categories.csv
# print("Resultados del metodo duplicated().sum(): ")
# print(df_ecommerce_categories.duplicated(subset=['category_id']).sum()) No hay duplicados en PK

# ecommerce_customers.csv
# print("Resultados del metodo duplicated().sum(): ")
# print(df_ecommerce_customers.duplicated(subset=['customer_id']).sum()) No hay duplicados en PK

# ecommerce_inventory.csv
# print("Resultados del metodo duplicated().sum(): ")
# print(df_ecommerce_inventory.duplicated(subset=['inventory_id']).sum()) No hay duplicados en PK

# ecommerce_order_items.csv
# print("Resultados del metodo duplicated().sum(): ")
# print(df_ecommerce_order_items.duplicated(subset=['order_item_id']).sum()) No hay duplicados en PK

# ecommerce_orders.csv
# print("Resultados del metodo duplicated().sum(): ")
# print(df_ecommerce_orders.duplicated(subset=['order_id']).sum()) No hay duplicados en PK

# ecommerce_products.csv
# print("Resultados del metodo duplicated().sum(): ")
# print(df_ecommerce_products.duplicated(subset=['product_id']).sum()) No hay duplicados en PK

# ecommerce_promotions.csv
# print("Resultados del metodo duplicated().sum(): ")
# print(df_ecommerce_promotions.duplicated(subset=['promotion_id']).sum()) No hay duplicados en PK

# ecommerce_reviews.csv
# print("Resultados del metodo duplicated().sum(): ")
# print(df_ecommerce_reviews.duplicated(subset=['review_id']).sum()) No hay duplicados en PK

# ecommerce_suppliers.csv
# print("Resultados del metodo duplicated().sum(): ")
# print(df_ecommerce_suppliers.duplicated(subset=['supplier_id']).sum()) No hay duplicados en PK

# ecommerce_warehouses.csv
# print("Resultados del metodo duplicated().sum(): ")
# print(df_ecommerce_warehouses.duplicated(subset=['warehouse_id']).sum()) No hay duplicados en PK


#  PASO 6 - TRATAMIENTO TIPOS DE DATOS

# ecommerce_brands.csv
# Tipos de datos: OK
# print("Resultados del metodo info(): ")
# df_ecommerce_brands.info()
# print(df_ecommerce_brands.head())

# ecommerce_categories.csv
print("\n Resultados del metodo info() en df_ecommerce_categories (primera aproximación):")
df_ecommerce_categories.info() 
print(df_ecommerce_categories.head(10))
# Convertir el tipo de dato de float a int
df_ecommerce_categories['parent_category_id'] = df_ecommerce_categories['parent_category_id'].astype(int)
print("\n Resultados del metodo info() en df_ecommerce_categories luego de convertir 'parent_category_id':")
df_ecommerce_categories.info() 
print(df_ecommerce_categories.head(10))

# ecommerce_customers.csv
# print("Resultados del metodo info():")
# df_ecommerce_customers.info() No tiene nulos

# ecommerce_inventory.csv
# print("Resultados del metodo info():")
# df_ecommerce_inventory.info() No tiene nulos

# ecommerce_order_items.csv
# print("Resultados del metodo info():")
# df_ecommerce_order_items.info() No tiene nulos

# ecommerce_orders.csv
print("\n Resultados del metodo info() en df_ecommerce_orders (primera aproximación):")
df_ecommerce_orders.info() 
print(df_ecommerce_orders.head(10))
# Convertir el tipo de dato de float a int
df_ecommerce_orders['promotion_id'] = df_ecommerce_orders['promotion_id'].astype(int)
# Convertir el tipo de dato de object a datetime
df_ecommerce_orders['order_date'] = pd.to_datetime(df_ecommerce_orders['order_date'],errors='coerce')
print("\n Resultados del metodo info() en df_ecommerce_orders luego de convertir 'promotion_id' y 'order_date':")
df_ecommerce_orders.info() 
print(df_ecommerce_orders.head(10))

# ecommerce_products.csv
# print("Resultados del metodo info():")
# df_ecommerce_products.info() No tiene nulos

# ecommerce_promotions.csv
# print("Resultados del metodo info():")
# df_ecommerce_promotions.info() No tiene nulos

# ecommerce_reviews.csv
# print("Resultados del metodo info():")
# df_ecommerce_reviews.info() No tiene nulos

# ecommerce_suppliers.csv
# print("Resultados del metodo info():")
# df_ecommerce_suppliers.info() No tiene nulos

# ecommerce_warehouses.csv
# print("Resultados del metodo info():")
# df_ecommerce_warehouses.info() No tiene nulos


# PASO 7 - PREGUNTAS DE NEGOCIO

# 1. ¿Cuáles son los 5 clientes que más gastaron? 
# Agrupamos por customer_id y sumamos total_amount
ventas_cliente = df_ecommerce_orders.groupby('customer_id').agg({
    'total_amount': 'sum',
    'order_id': 'count'
}).rename(columns={'total_amount': 'total_gastado', 'order_id': 'cantidad_ordenes'})
ventas_cliente = ventas_cliente.sort_values('total_gastado', ascending=False)
print('\n Top 5 clientes: ')
print(ventas_cliente.head())


# 2. ¿Cuál es el producto más vendido (por cantidad)? 
# Primero unimos orders con order_items para tener quantity
# Agrupamos por product_id y sumamos quantity
productos_vendidos = df_ecommerce_order_items.groupby('product_id')['quantity'].sum().sort_values(ascending=False)
print(f"\n Producto más vendido: ID {productos_vendidos.idxmax()} ({productos_vendidos.max()} unidades)")


# 3. ¿Cómo evolucionaron las ventas mes a mes?
# Agrupamos por mes y sumamos total_amount
df_ecommerce_orders['mes'] = df_ecommerce_orders['order_date'].dt.to_period('M')
ventas_mes = df_ecommerce_orders.groupby('mes')['total_amount'].sum().reset_index()
ventas_mes.columns = ['mes', 'total_ventas']
print("\n Ventas por mes:")
print(ventas_mes)


# PASO 8 - EXPORTAR A CSV
output_path = "C:/Users/lucia/OneDrive/Escritorio/Data Engineering Academy/mi-primer-etl/output"

ventas_cliente.to_csv(f"{output_path}/ventas_por_cliente.csv", index=False)
ventas_mes.to_csv(f"{output_path}/ventas_por_mes.csv", index=False)
df_ecommerce_orders.to_csv(f"{output_path}/orders_clean.csv", index=False)
print("Archivos CSV guardados en output/")


# PASO 9 - EXPORTAR A PARQUET
df_ecommerce_orders.to_parquet(f"{output_path}/orders_clean.parquet", index=False)
csv_size = os.path.getsize(f"{output_path}/orders_clean.csv") / 1024
parquet_size = os.path.getsize(f"{output_path}/orders_clean.parquet") / 1024
print(f"Tamaño CSV: {csv_size:.1f} KB")
print(f"Tamaño Parquet: {parquet_size:.1f} KB")
print(f"Parquet es {csv_size/parquet_size:.1f}x más chico")