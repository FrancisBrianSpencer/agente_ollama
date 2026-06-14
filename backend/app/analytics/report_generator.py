"""
report_generator.py

Generador central de reportes.

## Responsabilidad:

Transformar dashboards calculados
en reportes interpretables.

NO consulta SQL.
NO llama IA.
NO genera PDFs todavía.

Entrada:

dashboard_builder.build()

Salida:

{
title,
generated_at,
sections
}

## Uso futuro:

dashboard_builder
↓

report_generator
↓

pdf_exporter
word_exporter
api/report
"""

from datetime import datetime

class ReportGenerator:
    """
    Constructor de reportes.
    """

    def build(
        self,
        dashboard
    ):
        """
        Genera reporte completo.
    
        Parámetros
        ----------
        dashboard : dict
    
        Retorna
        -------
        dict
        """
    
        return {
    
            "title":
            "Reporte Ejecutivo",
    
            "generated_at":
            datetime.utcnow().isoformat(),
    
            "sections": [
    
                self.summary_section(
                    dashboard
                ),
    
                self.sales_section(
                    dashboard
                ),
    
                self.kpi_section(
                    dashboard
                )
            ]
        }
    
    def summary_section(
        self,
        dashboard
    ):
        """
        Construye resumen ejecutivo.
        """
    
        summary = dashboard.get(
            "summary",
            {}
        )
    
        return {
    
            "section":
            "Resumen",
    
            "content": {
    
                "ingresos":
    
                summary.get(
                    "total_revenue"
                ),
    
                "ticket_promedio":
    
                summary.get(
                    "average_ticket"
                )
            }
        }
    
    def sales_section(
        self,
        dashboard
    ):
        """
        Construye análisis comercial.
        """
    
        sales = dashboard.get(
            "sales",
            {}
        )
    
        return {
    
            "section":
            "Ventas",
    
            "content": {
    
                "producto_destacado":
    
                sales.get(
                    "top_product"
                ),
    
                "ranking":
    
                sales.get(
                    "ranking"
                ),
    
                "empates":
    
                sales.get(
                    "ties"
                )
            }
        }
    
    def kpi_section(
        self,
        dashboard
    ):
        """
        Construye bloque KPI.
        """
    
        kpis = dashboard.get(
            "kpis",
            {}
        )
    
        return {
    
            "section":
            "KPIs",
    
            "content": {
    
                "promedio":
    
                kpis.get(
                    "average"
                ),
    
                "variacion":
    
                kpis.get(
                    "variation"
                ),
    
                "ranking":
    
                kpis.get(
                    "ranking"
                )
            }
        }
    
    
# Instancia reutilizable
    
report_generator = ReportGenerator()
    