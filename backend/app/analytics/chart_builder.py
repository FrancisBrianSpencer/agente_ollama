"""
chart_builder.py

Constructor central de gráficos.

## Responsabilidad

Transformar resultados estructurados
(rows o dashboards)
en especificaciones gráficas.

NO consulta SQL.
NO genera PDF.
NO llama IA.

Entrada:

[
{
"Producto":"Combo A",
"Monto":100
}
]

Salida:

{
"chart_type":"bar",
"title":"Ventas por producto",
"labels":[...],
"values":[...]
}

## Uso futuro

dashboard_builder
↓

chart_builder
↓

report_generator
↓

pdf_exporter

↓

UI report
"""

class ChartBuilder:
    """
    Constructor de gráficos.
    """
    
    def build_bar(
        self,
        rows,
        category_field,
        value_field,
        title="Gráfico"
    ):
        """
        Construye gráfico tipo barras.
        """
    
        if not rows:
    
            return {
                "chart_type": "bar",
                "title": title,
                "labels": [],
                "values": []
            }
    
        labels = []
        values = []
    
        for row in rows:
    
            labels.append(
                row.get(
                    category_field
                )
            )
    
            values.append(
                row.get(
                    value_field,
                    0
                )
            )
    
        return {
    
            "chart_type":
            "bar",
    
            "title":
            title,
    
            "labels":
            labels,
    
            "values":
            values
        }
    
    def build_line(
        self,
        rows,
        x_field,
        y_field,
        title="Serie temporal"
    ):
        """
        Construye gráfico lineal.
        """
    
        if not rows:
    
            return {
                "chart_type": "line",
                "title": title,
                "labels": [],
                "values": []
            }
    
        return {
    
            "chart_type":
            "line",
    
            "title":
            title,
    
            "labels": [
    
                r.get(
                    x_field
                )
    
                for r in rows
            ],
    
            "values": [
    
                r.get(
                    y_field,
                    0
                )
    
                for r in rows
            ]
        }
    
    def build_pie(
        self,
        rows,
        category_field,
        value_field,
        title="Distribución"
    ):
        """
        Construye gráfico circular.
        """
    
        total = sum(
    
            r.get(
                value_field,
                0
            )
    
            for r in rows
    
        )
    
        if total == 0:
    
            return {
    
                "chart_type":
                "pie",
    
                "title":
                title,
    
                "segments": []
            }
    
        segments = []
    
        for row in rows:
    
            value = row.get(
                value_field,
                0
            )
    
            percent = round(
                value
                /
                total
                *
                100,
                2
            )
    
            segments.append({
    
                "label":
    
                row.get(
                    category_field
                ),
    
                "value":
                value,
    
                "percentage":
                percent
            })
    
        return {
    
            "chart_type":
            "pie",
    
            "title":
            title,
    
            "segments":
            segments
        }
    
    def build_auto(
        self,
        rows,
        category_field,
        value_field
    ):
        """
        Selecciona automáticamente
        el gráfico.
        """
    
        count = len(rows)
    
        if count <= 5:
    
            return self.build_pie(
    
                rows,
    
                category_field,
    
                value_field,
    
                title="Distribución"
            )
    
        return self.build_bar(
    
            rows,
    
            category_field,
    
            value_field,
    
            title="Comparación"
        )

chart_builder = ChartBuilder()
