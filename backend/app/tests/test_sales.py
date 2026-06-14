from app.analytics.sales_library import (
    sales_library
)

rows = [
    {
        "Producto": "Combo Sábado",
        "total": 63600
    },
    {
        "Producto": "Combo Domingo",
        "total": 63600
    },
    {
        "Producto": "Combo Lunes",
        "total": 45600
    }
]

print(
    sales_library.top_product(
        rows
    )
)

print(
    sales_library.detect_ties(
        rows
    )
)

print(
    sales_library.ranking(
        rows
    )
)