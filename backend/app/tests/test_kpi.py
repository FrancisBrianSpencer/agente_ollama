from app.analytics.kpi_library import kpi_library


data = [
    {"ventas": 100},
    {"ventas": 200},
    {"ventas": 300}
]

print(
    kpi_library.calculate_average(
        data,
        "ventas"
    )
)