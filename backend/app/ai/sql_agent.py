# Importa el administrador de DuckDB ya instanciado.
# Se utiliza para obtener datasets disponibles y metadata.
from app.analytics.duckdb_manager import duckdb_manager

# Cliente que se comunica con Ollama / DeepSeek.
# ask_model(prompt) → retorna texto generado por el modelo.
from app.ai.ollama_client import ask_model

# Patrones analíticos predefinidos
from app.analytics.analytics_patterns import (
    detect_analytics_pattern
)


def build_dataset_context():
    """
    Construye un resumen textual de todos los datasets cargados.

    Ejemplo de salida:

    Tabla: ventas
    Columnas: fecha, producto, monto
    Filas: 84

    Tabla: clientes
    Columnas: id, nombre
    Filas: 500
    """

    tables = []

    # Recupera todas las tablas registradas en DuckDB
    for table in duckdb_manager.list_tables():

        # Obtiene columnas y cantidad de filas
        info = duckdb_manager.get_table_info(table)

        # Agrega descripción del dataset
        tables.append(
            f"""
Tabla: {table}
Columnas: {', '.join(info["columns"])}
Filas: {info["rows"]}
"""
        )

    # Devuelve texto consolidado
    return "\n".join(tables)


def generate_sql(user_question: str):
    """
    Convierte lenguaje natural a SQL.

    Primero intenta resolver mediante
    patrones conocidos.

    Si no encuentra patrón,
    utiliza DeepSeek.
    """

    # ----------------------------------
    # Intentar patrón analítico
    # ----------------------------------

    pattern_sql = detect_analytics_pattern(
        user_question
    )

    if pattern_sql:

        print(
            "\nPATRÓN ANALÍTICO DETECTADO"
        )

        print(pattern_sql)

        return (
            pattern_sql
            .strip()
            .rstrip(";")
        )

    # ----------------------------------
    # Flujo IA (actual)
    # ----------------------------------

    context = build_dataset_context()

    # Construye contexto disponible
    context = build_dataset_context()

    # Prompt reforzado para minimizar
    # razonamiento y formatos innecesarios
    prompt = f"""
Tu tarea es generar UNA sola consulta SQL para DuckDB.

Reglas obligatorias:

1. SOLO devolver SQL.
2. La respuesta DEBE comenzar con SELECT.
3. NO explicar.
4. NO markdown.
5. NO usar ```sql
6. NO usar <think>
7. NO usar múltiples sentencias.
8. NO usar punto y coma final.

IMPORTANTE:

Si una columna parece fecha
pero es VARCHAR:

usar:

STRPTIME(
    columna,
    '%d-%m-%Y'
)

Ejemplo:

SELECT *
FROM ventas
WHERE EXTRACT(
    MONTH
    FROM STRPTIME(
        Fecha,
        '%d-%m-%Y'
    )
)=3

Datasets disponibles:

{context}

Pregunta:

{user_question}
"""

    # Solicita generación al modelo
    sql = ask_model(prompt)

    print("\nRESPUESTA RAW:")
    print(sql)

    # Limpieza inicial
    sql = sql.strip()

    # Eliminar markdown
    sql = (
        sql
        .replace("```sql", "")
        .replace("```", "")
    )

    # Eliminar razonamiento DeepSeek
    if "</think>" in sql:
        sql = sql.split("</think>")[-1]

    # Eliminar espacios
    sql = sql.strip()

    # Eliminar punto y coma final
    sql = sql.rstrip(";")

    print("\nSQL LIMPIO:")
    print(sql)

    return sql