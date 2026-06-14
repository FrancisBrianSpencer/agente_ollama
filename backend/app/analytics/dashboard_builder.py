"""
dashboard_builder.py

Construye dashboards reutilizando
las librerías analíticas existentes.

NO ejecuta SQL.
NO llama IA.

Entrada:
rows

Salida:
{
    summary,
    sales,
    kpis
}
"""

from app.analytics.kpi_library import (
    kpi_library
)

from app.analytics.sales_library import (
    sales_library
)

from app.analytics.finance_library import (
    finance_library
)


class DashboardBuilder:
    """
    Constructor de dashboards.
    """

    def build(
        self,
        rows,
        amount_field="Monto",
        category_field="Producto"
    ):
        """
        Construye dashboard completo.
        """

        return {

            "summary":

                self.build_summary(
                    rows,
                    amount_field
                ),

            "sales":

                self.build_sales(
                    rows,
                    amount_field,
                    category_field
                ),

            "kpis":

                self.build_kpis(
                    rows,
                    amount_field
                )
        }

    def build_summary(
        self,
        rows,
        amount_field
    ):
        """
        Indicadores financieros.
        """

        return {

            "total_revenue":

                finance_library
                .calculate_total_revenue(
                    rows,
                    amount_field
                ),

            "average_ticket":

                finance_library
                .calculate_average_ticket(
                    rows,
                    amount_field
                )
        }

    def build_sales(
        self,
        rows,
        amount_field,
        category_field
    ):
        """
        Indicadores comerciales.
        """

        return {

            "top_product":

                sales_library
                .top_product(
                    rows
                ),

            "ranking":

                sales_library
                .ranking(
                    rows
                ),

            "ties":

                sales_library
                .detect_ties(
                    rows
                )
        }

    def build_kpis(
        self,
        rows,
        amount_field
    ):
        """
        KPIs reutilizables.
        """

        numeric = [

            row.get(
                amount_field,
                0
            )

            for row in rows

            if isinstance(
                row.get(
                    amount_field
                ),
                (
                    int,
                    float
                )
            )
        ]

        return {

            "average":

                kpi_library
                .calculate_average(
                    rows,
                    amount_field
                ),

            "variation":

                kpi_library
                .calculate_variation(
                    numeric
                ),

            "ranking":

                kpi_library
                .calculate_ranking(
                    rows,
                    amount_field,
                    top=5
                )
        }


# Instancia reutilizable

dashboard_builder = DashboardBuilder()