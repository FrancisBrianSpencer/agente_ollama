"""
pdf_exporter.py

Exportador PDF.

## Responsabilidad

Convertir reportes estructurados
a archivos PDF.

Entrada:

report_generator.build()

Salida:

exports/report.pdf

Este módulo:

✓ NO consulta SQL
✓ NO llama IA
✓ NO calcula KPIs

Solo exporta.

Flujo:

dashboard_builder
↓

report_generator
↓

pdf_exporter
"""

from pathlib import Path
from datetime import datetime

from reportlab.platypus import (
SimpleDocTemplate,
Paragraph,
Spacer
)

from reportlab.lib.styles import (
getSampleStyleSheet
)

from reportlab.lib.units import mm

class PDFExporter:
    """
    Constructor PDF.
    """
    
    EXPORT_PATH = "/data/exports"
    
    def export(
        self,
        report
    ):
        """
        Genera PDF.
    
        Parámetros
        ----------
        report : dict
    
        Retorna
        -------
        str
        """
    
        Path(
            self.EXPORT_PATH
        ).mkdir(
            parents=True,
            exist_ok=True
        )
    
        filename = (
            f"report_"
            f"{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}"
            ".pdf"
        )
    
        output = (
            f"{self.EXPORT_PATH}/"
            f"{filename}"
        )
    
        doc = SimpleDocTemplate(
    
            output,
    
            leftMargin=20 * mm,
            rightMargin=20 * mm,
            topMargin=20 * mm,
            bottomMargin=20 * mm
    
        )
    
        styles = getSampleStyleSheet()
    
        story = []
    
        # -------------------
        # Título
        # -------------------
    
        story.append(
    
            Paragraph(
                report["title"],
                styles["Title"]
            )
    
        )
    
        story.append(
            Spacer(
                1,
                20
            )
        )
    
        # -------------------
        # Fecha
        # -------------------
    
        story.append(
    
            Paragraph(
    
                (
                    "Generado: "
                    +
                    report[
                        "generated_at"
                    ]
                ),
    
                styles[
                    "Normal"
                ]
    
            )
    
        )
    
        story.append(
            Spacer(
                1,
                20
            )
        )
    
        # -------------------
        # Secciones
        # -------------------
    
        for section in report.get(
            "sections",
            []
        ):
    
            story.append(
    
                Paragraph(
    
                    section[
                        "section"
                    ],
    
                    styles[
                        "Heading1"
                    ]
    
                )
    
            )
    
            content = section.get(
                "content",
                {}
            )
    
            for key, value in content.items():
    
                story.append(
    
                    Paragraph(
    
                        f"<b>{key}</b>: {value}",
    
                        styles[
                            "BodyText"
                        ]
    
                    )
    
                )
    
            story.append(
                Spacer(
                    1,
                    15
                )
            )
    
        doc.build(
            story
        )
    
        return output
    
# Instancia reutilizable

pdf_exporter = PDFExporter()
