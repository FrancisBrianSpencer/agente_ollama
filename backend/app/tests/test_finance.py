from app.analytics.finance_library import (
    finance_library
)

rows = [

    {
        "Producto": "Combo A",
        "Monto": 100
    },

    {
        "Producto": "Combo B",
        "Monto": 300
    },

    {
        "Producto": "Combo A",
        "Monto": 200
    }

]

print(
    finance_library
    .calculate_total_revenue(
        rows
    )
)

print(
    finance_library
    .calculate_average_ticket(
        rows
    )
)

print(
    finance_library
    .calculate_growth_rate(
        1000,
        1250
    )
)

print(
    finance_library
    .revenue_distribution(
        rows
    )
)