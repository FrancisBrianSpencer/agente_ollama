from app.analytics.duckdb_manager import duckdb_manager


class QueryService:

    @staticmethod
    def execute_sql(sql: str):

        sql = sql.strip()
        sql_upper = sql.upper()

        allowed = (
            sql_upper.startswith("SELECT")
            or sql_upper.startswith("SHOW")
            or sql_upper.startswith("DESCRIBE")
        )

        if not allowed:
            raise ValueError(
                "Solo se permiten SELECT, SHOW y DESCRIBE"
            )

        forbidden = [
            "DROP",
            "DELETE",
            "UPDATE",
            "INSERT",
            "ALTER",
            "TRUNCATE",
            "CREATE",
            "REPLACE"
        ]

        for keyword in forbidden:
            if keyword in sql_upper:
                raise ValueError(
                    f"Operación no permitida: {keyword}"
                )

        if ";" in sql:
            raise ValueError(
                "No se permiten múltiples sentencias SQL"
            )

        try:

            return duckdb_manager.execute_query(sql)

        except Exception as e:

            return {
                "status": "error",
                "message": str(e)
            }


query_service = QueryService()