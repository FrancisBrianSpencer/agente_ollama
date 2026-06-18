from pprint import pprint

from app.analytics.chart_builder import (
chart_builder
)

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

print("\n===== BAR =====\n")

bar = chart_builder.build_bar(


rows,

category_field="Producto",

value_field="Monto",

title="Ventas por producto"


)

pprint(bar)

print("\n===== PIE =====\n")

pie = chart_builder.build_pie(


rows,

category_field="Producto",

value_field="Monto",

title="Participación"


)

pprint(pie)

print("\n===== AUTO =====\n")

auto = chart_builder.build_auto(


rows,

category_field="Producto",

value_field="Monto"


)

pprint(auto)

print("\n✓ TEST CHART BUILDER OK\n")
