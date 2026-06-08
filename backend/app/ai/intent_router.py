"""
Clasificador de intención.

Objetivo:
Decidir si una pregunta necesita:

- chat
- dataset
- hybrid

IMPORTANTE:
La existencia de datasets NO implica usarlos.

Se utiliza metadata real de DuckDB
para decidir.
"""
from app.analytics.duckdb_manager import duckdb_manager
from app.ai.ollama_client import ask_model

def build_dataset_summary():
    """
    Construye contexto corto
    de datasets disponibles.
    """

    tables = []

    try:

        for table in duckdb_manager.list_tables():

            info = (
                duckdb_manager
                .get_table_info(
                    table
                )
            )

            tables.append(
                f"""
Tabla:
{table}

Columnas:
{", ".join(info["columns"])}

Filas:
{info["rows"]}
"""
            )

    except Exception:

        return "Sin datasets"

    return "\n".join(
        tables
    )


def classify_query(
    user_prompt,
    datasets_exist=True
):
    """
    Decide origen de datos.
    """

    print(
        "\n===== INTENT ROUTER ====="
    )

    print(
        "Pregunta:"
    )

    print(
        user_prompt
    )

    if not datasets_exist:

        return "chat"

    dataset_context = (
        build_dataset_summary()
    )

    prompt = f"""
Tu tarea NO es responder.

Debes decidir si
los datasets disponibles
son relevantes.

Datasets:

{dataset_context}

Responde SOLO:

chat
dataset
hybrid

Reglas:

chat:
La respuesta NO depende
del contenido de tablas.

dataset:
La respuesta requiere
consultar tablas.

hybrid:
Usa tablas +
conocimiento general.

Ejemplos:

Pregunta:
¿Cuántos registros hay?

→ dataset


Pregunta:
¿Quién fue Alan Turing?

→ chat


Pregunta:
¿Qué países exportan más palta?

→ chat


Pregunta:
Compara mis ventas
con una estrategia comercial.

→ hybrid


Pregunta:

{user_prompt}
"""

    try:

        result = (
            ask_model(
                prompt
            )
            .lower()
            .strip()
        )

        print(
            "\nCLASIFICACIÓN:"
        )

        print(
            result
        )

        if result == "dataset":

            return "dataset"

        if result == "hybrid":

            return "hybrid"

        return "chat"

    except Exception as e:

        print(
            "\nERROR ROUTER"
        )

        print(
            e
        )

        return "chat"