"""
finance_library.py

Biblioteca financiera reutilizable.

Objetivo:
---------

Centralizar cálculos financieros comunes para que:

- SQL Agent no tenga que calcular todo.
- Reportes reutilicen lógica.
- Dashboards consuman métricas ya procesadas.
- Preparar terreno para Sprint 4 y reportes gráficos.

Este módulo NO ejecuta SQL.

Opera sobre resultados ya obtenidos
desde DuckDB.
"""


class FinanceLibrary:
    """
    Biblioteca de métricas financieras.
    """

    def calculate_total_revenue(
        self,
        rows: list,
        field: str = "Monto"
    ):
        """
        Calcula ingresos totales.

        Parámetros
        ----------
        rows : list[dict]

        field : str
            Columna monetaria.

        Retorna
        -------
        dict
        """

        total = sum(
            float(
                row.get(field, 0)
            )
            for row in rows
        )

        return {
            "metric": "total_revenue",
            "value": round(total, 2),
            "interpretation":
                "Ingresos acumulados"
        }

    def calculate_average_ticket(
        self,
        rows: list,
        field: str = "Monto"
    ):
        """
        Ticket promedio.

        Fórmula:

        ventas_totales / cantidad_ventas
        """

        if not rows:

            return {
                "metric": "average_ticket",
                "value": 0,
                "interpretation":"Sin datos"
            }

        total = sum(
            float(
                r.get(field, 0)
            )
            for r in rows
        )

        avg = total / len(rows)

        return {
            "metric": "average_ticket",
            "value": round(avg, 2),
            "interpretation":
                "Ingreso promedio por venta"
        }

    def calculate_growth_rate(
        self,
        previous: float,
        current: float
    ):
        """
        Crecimiento porcentual.

        Fórmula:

        (
            actual-anterior
        ) / anterior
        """

        if previous == 0:

            return {
                "metric": "growth_rate",
                "value": None,
                "interpretation":
                    "Sin base comparativa"
            }

        growth = (
            (
                current
                -
                previous
            )
            /
            previous
        ) * 100

        return {
            "metric": "growth_rate",
            "value":
                round(
                    growth,
                    2
                ),
            "interpretation":
                "Variación porcentual"
        }

    def revenue_distribution(
        self,
        rows: list,
        category_field="Producto",
        value_field="Monto"
    ):
        """
        Distribución porcentual
        por categoría.

        Ejemplo:

        Combo Sábado → 17%
        Combo Domingo → 17%
        """

        total = sum(
            float(
                r[value_field]
            )
            for r in rows
        )

        if total == 0:
            return []

        groups = {}

        for row in rows:

            key = row[category_field]

            groups[key] = (
                groups.get(
                    key,
                    0
                )
                +
                float(
                    row[value_field]
                )
            )

        result = []

        for k, v in groups.items():

            result.append({

                "category": k,

                "percentage":

                round(
                    (
                        v
                        /
                        total
                    )
                    *
                    100,
                    2
                )

            })

        return sorted(
            result,
            key=lambda x:
            x["percentage"],
            reverse=True
        )


# Instancia global
finance_library = FinanceLibrary()