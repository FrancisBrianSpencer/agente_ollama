"""
test_pdf_export.py

Prueba completa:

DuckDB
↓
dashboard_builder
↓
report_generator
↓
pdf_exporter

## Objetivo:

Verificar que el PDF
se genere correctamente.
"""

from pprint import pprint

from app.analytics.query_service import (
query_service
)

from app.analytics.dashboard_builder import (
dashboard_builder
)

from app.analytics.report_generator import (
report_generator
)

from app.analytics.pdf_exporter import (
pdf_exporter
)

print(
"\n===== PDF REPORT TEST =====\n"
)

# -------------------------

# Consulta real

# -------------------------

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

print(
"\nROWS:\n"
)

pprint(
rows
)

# -------------------------

# Dashboard

# -------------------------

dashboard = dashboard_builder.build(


rows,

amount_field="Monto",

category_field="Producto"


)

print(
"\nDASHBOARD:\n"
)

pprint(
dashboard
)

# -------------------------

# Reporte

# -------------------------

report = report_generator.build(
dashboard
)

print(
"\nREPORT:\n"
)

pprint(
report
)

# -------------------------

# Exportar PDF

# -------------------------

pdf = pdf_exporter.export(
report
)

print(
"\nPDF:\n"
)

print(
pdf
)

assert pdf.endswith(
".pdf"
)

print(
"\n✓ PDF EXPORT OK\n"
)
