"""
analytics_patterns.py

Motor de patrones analíticos.

Objetivo:
----------
Resolver preguntas frecuentes de análisis de datos
sin utilizar el LLM.

Beneficios:
-----------
- Menos consumo de Ollama.
- Menos timeouts.
- Respuestas más rápidas.
- SQL consistente.
- Escalable para futuros sprints.

Flujo:
-------
Pregunta usuario
        ↓
detect_analytics_pattern()
        ↓
¿Patrón conocido?
        ↓
SI  → SQL directo
NO  → DeepSeek genera SQL
"""


def detect_analytics_pattern(question: str):
    """
    Detecta patrones analíticos frecuentes.

    Parámetros
    ----------
    question : str

    Retorna
    -------
    str | None

    SQL listo para ejecutar
    o None si no existe coincidencia.
    """

    q = question.lower().strip()

    # ==================================================
    # REGISTROS
    # ==================================================

    if any(
        phrase in q
        for phrase in [
            "cuántos registros",
            "cuantos registros",
            "cantidad de registros",
            "total de registros"
        ]
    ):
        return """
SELECT
    COUNT(*) AS total_registros
FROM ejemplo_ventas___hoja_1
"""

    # ==================================================
    # PROMEDIOS
    # ==================================================

    if any(
        phrase in q
        for phrase in [
            "promedio",
            "media",
            "promedio de ventas"
        ]
    ):
        return """
SELECT
    AVG(Monto) AS promedio
FROM ejemplo_ventas___hoja_1
"""

    # ==================================================
    # PRODUCTO MÁS VENDIDO
    # ==================================================

    if any(
        phrase in q
        for phrase in [
            "producto más vendido",
            "producto mas vendido",
            "qué producto vendió más",
            "que producto vendio mas"
        ]
    ):
        return """
SELECT
    Producto,
    SUM(Monto) AS total
FROM ejemplo_ventas___hoja_1
GROUP BY Producto
ORDER BY total DESC
LIMIT 1
"""

    # ==================================================
    # TOP 3 PRODUCTOS
    # ==================================================

    if (
        "3 productos" in q
        and "vendidos" in q
    ):
        return """
SELECT
    Producto,
    SUM(Monto) AS total
FROM ejemplo_ventas___hoja_1
GROUP BY Producto
ORDER BY total DESC
LIMIT 3
"""

    # ==================================================
    # PRODUCTOS MÁS VALIOSOS
    # ==================================================

    if (
        "más valiosos" in q
        or "mas valiosos" in q
    ):
        return """
SELECT
    Producto,
    SUM(Monto) AS total_venta
FROM ejemplo_ventas___hoja_1
GROUP BY Producto
ORDER BY total_venta DESC
"""
    
    # ==================================================
    # DÍA CON MÁS INGRESOS
    # ==================================================

    if (
        "día de la semana" in q
        and "ingresos" in q
    ):
        return """
SELECT
    STRFTIME(
        STRPTIME(Fecha,'%d-%m-%Y'),
        '%A'
    ) AS dia_semana,
    SUM(Monto) AS total_ingresos
FROM ejemplo_ventas___hoja_1
GROUP BY dia_semana
ORDER BY total_ingresos DESC
LIMIT 1
"""

    # ==================================================
    # PORCENTAJE DE INGRESOS
    # ==================================================

    if "porcentaje" in q:

        return """
SELECT
    ROUND(
        (
            SUM(
                CASE
                    WHEN Producto = 'Combo Sábado'
                    THEN Monto
                    ELSE 0
                END
            ) * 100.0
        )
        /
        SUM(Monto),
        2
    ) AS porcentaje
FROM ejemplo_ventas___hoja_1
"""

    # ==================================================
    # FIN DE SEMANA VS DÍA HÁBIL
    # ==================================================

    if (
        "fin de semana" in q
        or "día hábil" in q
        or "dia habil" in q
    ):
        return """
SELECT
    CASE
        WHEN EXTRACT(
            DOW
            FROM STRPTIME(
                Fecha,
                '%d-%m-%Y'
            )
        ) IN (0,6)
        THEN 'Fin de semana'
        ELSE 'Día hábil'
    END AS tipo_dia,

    SUM(Monto) AS total_ventas

FROM ejemplo_ventas___hoja_1

GROUP BY tipo_dia
ORDER BY total_ventas DESC
"""

    # ==================================================
    # RESUMEN EJECUTIVO
    # ==================================================

    if any(
        phrase in q
        for phrase in [
            "cómo va mi negocio",
            "como va mi negocio",
            "resumen del negocio",
            "estado del negocio",
            "rendimiento del negocio"
        ]
    ):
        return """
SELECT
    COUNT(*) AS total_registros,
    SUM(Monto) AS ventas_totales,
    AVG(Monto) AS ticket_promedio,
    COUNT(DISTINCT Producto) AS productos_distintos
FROM ejemplo_ventas___hoja_1
"""

    # ==================================================
    # SIN COINCIDENCIA
    # ==================================================

    return None