"""
test_report.py

Prueba completa:

SQL
↓
Dashboard
↓
Reporte

Ejecutar:

python -m app.tests.test_report
"""

from pprint import pprint

# Consulta SQL segura

from app.analytics.query_service import (
query_service
)

# Constructor dashboard

from app.analytics.dashboard_builder import (
dashboard_builder
)

# Constructor reporte

from app.analytics.report_generator import (
report_generator
)

print("\n===== REPORT TEST =====\n")

# --------------------------------------------------

# Consulta real

# --------------------------------------------------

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

pprint(rows)

# --------------------------------------------------

# Dashboard

# --------------------------------------------------

dashboard = dashboard_builder.build(
rows,
amount_field="Monto",
category_field="Producto"
)

print("\nDASHBOARD:\n")

pprint(
dashboard
)

# --------------------------------------------------

# Reporte

# --------------------------------------------------

report = report_generator.build(
dashboard
)

print("\nREPORT:\n")

pprint(
report,
sort_dicts=False
)

# --------------------------------------------------

# Validaciones básicas

# --------------------------------------------------

assert (
"title"
in report
)

assert (
"sections"
in report
)

assert (
len(
report[
"sections"
]
)
> 0
)

print(
"\n✓ TEST REPORT OK\n"
)
