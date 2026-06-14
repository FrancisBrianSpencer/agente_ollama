from app.analytics.duckdb_manager import duckdb_manager

duckdb_manager.register_parquet(
    "ejemplo_ventas___hoja_1",
    "/data/parquet/ejemplo_ventas___hoja_1.parquet"
)