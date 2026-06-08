from fastapi import APIRouter
from pydantic import BaseModel
# Router de intención:
# decide si usar IA o SQL
from app.ai.intent_router import (
    classify_query
)

# Generador SQL
from app.ai.sql_agent import (
    generate_sql
)

# Servicio de ejecución SQL
from app.analytics.query_service import (
    query_service
)

# Gestor de datasets
from app.analytics.duckdb_manager import (
    duckdb_manager
)

# Cliente de IA tradicional
from app.ai.ollama_client import (
    ask_model
)

router = APIRouter()

class ChatRequest(BaseModel):
    prompt: str

@router.get("/health")
def health():
    return {"status":"ok"}

@router.post("/chat")
async def chat(request: ChatRequest):
    """
    Endpoint principal del agente.

    Flujo:

    Usuario
      ↓
    Clasificador de intención
      ↓
    DATASET → SQL → DuckDB
    CHAT → DeepSeek

    Mantiene compatibilidad
    con Sprint 1 y Sprint 2.
    """

    try:

        print("\n===== CHAT =====")

        # Detectar intención
        mode = classify_query(
            request.prompt
        )
        
        # Recuperar datasets disponibles
        datasets = (
            duckdb_manager
            .list_tables()
        )

        print("Datasets:")
        print(datasets)

        print("Modo:")
        print(mode)

        # Ruta híbrida
        if (
            mode == "hybrid"
            and datasets
        ):
        
            print(
                "Entrando Hybrid"
            )
        
            return {
        
                "mode":
                "hybrid",
        
                "response":
                (
                    "Las consultas híbridas "
                    "aún no están disponibles. "
                    "Próximamente se combinarán "
                    "datasets internos "
                    "con conocimiento externo."
                )
            }


        # Ruta analítica
        if (
            mode == "dataset"
            and datasets
        ):

            print(
                "Entrando SQL Agent"
            )

            # Generar SQL
            sql = (
                generate_sql(
                    request.prompt
                )
            )

            print(
                "SQL generado:"
            )

            print(sql)

            # Ejecutar consulta
            result = (
                query_service
                .execute_sql(
                    sql
                )
            )

            return {

                "mode":
                "dataset",

                "generated_sql":
                sql,

                "response":
                result
            }

        # Ruta conversación normal
        print(
            "Entrando Chat"
        )

        response = (
            ask_model(
                request.prompt
            )
        )

        return {

            "mode":
            "chat",

            "response":
            response
        }

    except Exception as e:

        print(
            "\nERROR CHAT"
        )

        print(e)

        return {

            "status":
            "error",

            "message":
            str(e)
        }