# Mi Primer ETL con Python

## Descripción
Pipeline ETL que procesa datos de e-commerce para generar métricas de ventas.

## Cómo correr
```bash
pip install pandas pyarrow
python etl.py
```

## Decisiones de limpieza
- **Nulos**: Verifiqué cada dataframe en busca de nulos. 
df_ecommerce_categories: decidí rellenar con el valor por defecto cero (0) la columna parent_category_id ya que el 70% de los valores de esa columna eran nulos.
df_ecommerce_orders: rellené los nulos de la columna promotion_id con cero (0), y rellené los nulos de la columna notes con "without note".
- **Duplicados**: Verifiqué cada dataframe en busca de duplicados. No se detectaron.
- **Tipos de datos**: Controlé los tipos de datos de cada dataframe para asegurarme de que fueran los correctos, de modo que luego me permitieran realizar las agregaciones y cálculos necesarios.
df_ecommerce_categories: convertí la columna parent_category_id de float64 a int64.
df_ecommerce_orders: convertí la columna promotion_id de float64 a int64.
                     convertí la columna order_date de object a datetime64.

## Output
- `ventas_por_cliente.csv`: Total gastado y cantidad de órdenes por cliente.
- `ventas_por_mes.csv`: Ventas totales por mes.
- `orders_clean.csv`: Dataset limpio en formato csv.
- `orders_clean.parquet`: Dataset limpio en formato optimizado.

## Autor
[Luciano Murua] - [04/02/2026]
"""