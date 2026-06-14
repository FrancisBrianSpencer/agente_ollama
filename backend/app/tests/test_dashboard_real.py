"""
test_dashboard_real.py

Prueba real utilizando DuckDB.

Flujo:

query_service
↓
SQL
↓
dashboard_builder
"""

from app.analytics.query_service import (
    query_service
)

from app.analytics.dashboard_builder import (
    dashboard_builder
)


print("\n===== DASHBOARD REAL =====\n")


# Consulta REAL al dataset

rows = query_service.execute_sql(
    """
SELECT
    Producto,
    SUM(Monto) AS Monto
FROM ejemplo_ventas___hoja_1
GROUP BY Producto
ORDER BY Monto DESC
"""
)


print("\nROWS:\n")
print(rows)


dashboard = dashboard_builder.build(
    rows,
    amount_field="Monto",
    category_field="Producto"
)


print("\nDASHBOARD:\n")

print(
    dashboard
)