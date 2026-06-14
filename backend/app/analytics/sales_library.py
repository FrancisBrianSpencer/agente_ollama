"""
sales_library.py

Biblioteca de análisis comercial.

Responsabilidad:
----------------

Transformar resultados obtenidos desde SQL
en métricas de negocio reutilizables.

NO ejecuta SQL.
NO llama IA.
NO conoce FastAPI.

Solo procesa datos ya calculados.

Ejemplo:

Entrada:

[
    {
        "Producto":"Combo Sábado",
        "total":63600
    }
]

Salida:

{
    "top_product":"Combo Sábado",
    "top_value":63600,
    "share_percent":17.91
}

Uso futuro:
-----------
- dashboard_builder.py
- report_generator.py
- endpoints KPI
"""


class SalesLibrary:
    """
    Biblioteca de métricas comerciales.
    """

    def total_sales(self, rows):
        """
        Calcula ventas totales.

        Parámetros
        ----------
        rows : list[dict]

        Retorna
        -------
        float
        """

        if not rows:
            return 0

        total = 0

        for row in rows:

            for value in row.values():

                if isinstance(value, (int, float)):

                    total += value

        return round(total, 2)

    def top_product(self, rows):
        """
        Obtiene producto con mayor venta.

        Parámetros
        ----------
        rows : list[dict]

        Retorna
        -------
        dict
        """

        if not rows:

            return {
                "top_product": None,
                "top_value": 0
            }

        first = rows[0]

        numeric = [
            v
            for v in first.values()
            if isinstance(v, (int, float))
        ]

        return {
            "top_product": first.get("Producto"),
            "top_value": numeric[0] if numeric else 0
        }

    def detect_ties(self, rows):
        """
        Detecta empates.

        Ejemplo:

        Combo Sábado → 63600
        Combo Domingo → 63600

        Resultado:

        {
            "has_ties": True
        }
        """

        if not rows:

            return {
                "has_ties": False
            }

        values = []

        for row in rows:

            numeric = [
                v
                for v in row.values()
                if isinstance(v, (int, float))
            ]

            if numeric:

                values.append(numeric[0])

        return {
            "has_ties": len(values) != len(set(values))
        }

    def percentage_share(
        self,
        partial,
        total
    ):
        """
        Calcula participación porcentual.

        Fórmula:

        parcial / total * 100
        """

        if total == 0:

            return 0

        return round(
            partial / total * 100,
            2
        )

    def ranking(self, rows):
        """
        Construye ranking.

        Retorna:

        [
            {
                "position":1,
                "Producto":"..."
            }
        ]
        """

        result = []

        for i, row in enumerate(
            rows,
            start=1
        ):

            result.append(
                {
                    "position": i,
                    **row
                }
            )

        return result


# Instancia reutilizable
sales_library = SalesLibrary()