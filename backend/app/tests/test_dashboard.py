"""
test_dashboard.py

Prueba de integración para dashboard_builder.

Objetivo:
---------
Validar que:

- dashboard_builder
- sales_library
- finance_library
- kpi_library

funcionen juntas.
"""

from app.analytics.dashboard_builder import (
    dashboard_builder
)


# Dataset de prueba
rows = [

    {
        "Producto": "Combo A",
        "Monto": 100
    },

    {
        "Producto": "Combo B",
        "Monto": 200
    },

    {
        "Producto": "Combo C",
        "Monto": 300
    }


]


print("\n===== DASHBOARD =====\n")


result = dashboard_builder.build(
    rows
)


print(result)