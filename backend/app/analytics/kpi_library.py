"""
kpi_library.py

Biblioteca central de indicadores (KPIs).

Objetivo
--------
Transformar resultados SQL (listas de diccionarios)
en métricas reutilizables para:

- Dashboards
- Reportes PDF
- Reportes Word
- Interpretación automática
- Comparaciones futuras

Diseño
------
Este módulo NO consulta DuckDB.

Recibe datos ya ejecutados por:

query_service
↓
execute_sql()

y devuelve:

{
    metric,
    value,
    interpretation
}
"""


class KPILibrary:
    """
    Motor central de indicadores.
    """

    @staticmethod
    def calculate_average(
        rows,
        field
    ):
        """
        Calcula promedio.

        Parámetros
        ----------
        rows : list[dict]

        field : str

        Retorna
        -------
        dict
        """

        values = [
            r[field]
            for r in rows
            if field in r
        ]

        if not values:

            return {
                "metric": "average",
                "value": 0,
                "interpretation":
                "Sin datos"
            }

        avg = sum(values) / len(values)

        return {
            "metric": "average",
            "value": round(avg, 2),
            "interpretation":
            "Promedio calculado"
        }

    @staticmethod
    def calculate_growth(
        current,
        previous
    ):
        """
        Calcula crecimiento porcentual.

        Fórmula:

        ((actual-previo)/previo)*100
        """

        if previous == 0:

            return {
                "metric": "growth",
                "value": None,
                "interpretation":
                "No comparable"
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

        if growth > 0:
            msg = "Crecimiento"

        elif growth < 0:
            msg = "Caída"

        else:
            msg = "Sin cambios"

        return {
            "metric": "growth",
            "value":
            round(growth, 2),
            "interpretation":
            msg
        }

    @staticmethod
    def calculate_percentage(
        part,
        total
    ):
        """
        Calcula porcentaje.
        """

        if total == 0:

            return {
                "metric":
                "percentage",

                "value":
                0,

                "interpretation":
                "Total vacío"
            }

        value = (
            part
            /
            total
        ) * 100

        return {

            "metric":
            "percentage",

            "value":
            round(value, 2),

            "interpretation":
            "Participación calculada"
        }

    @staticmethod
    def calculate_variation(
        values
    ):
        """
        Calcula variación.

        último - primero
        """

        if len(values) < 2:

            return {

                "metric":
                "variation",

                "value":
                0,

                "interpretation":
                "Datos insuficientes"
            }

        result = (
            values[-1]
            -
            values[0]
        )

        return {

            "metric":
            "variation",

            "value":
            result,

            "interpretation":
            "Variación detectada"
        }

    @staticmethod
    def calculate_ranking(
        rows,
        field,
        top=5
    ):
        """
        Ordena y retorna TOP.
        """

        ordered = sorted(
            rows,

            key=lambda x:
            x.get(
                field,
                0
            ),

            reverse=True
        )

        return {

            "metric":
            "ranking",

            "value":
            ordered[:top],

            "interpretation":
            f"Top {top}"
        }


# Instancia reutilizable

kpi_library = KPILibrary()