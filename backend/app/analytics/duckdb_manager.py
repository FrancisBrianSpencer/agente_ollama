import re
import duckdb

class DuckDBManager:
    def __init__(self):
        self.connection = duckdb.connect(
        "/data/analytics.duckdb",
        read_only=False
    )

    def sanitize_table_name(self,name: str) -> str:
        return re.sub(r"[^a-zA-Z0-9_]", "_", name)

    def register_parquet(self, dataset_name, parquet_path):
        table_name = self.sanitize_table_name(dataset_name)
        self.connection.execute(
            f"""CREATE OR REPLACE TABLE {table_name} AS
            SELECT * FROM read_parquet('{parquet_path}')"""
        )

    def list_tables(self):
        rows = self.connection.execute('SHOW TABLES').fetchall()
        return [r[0] for r in rows]

    def preview_table(self, table_name, limit=20):
        table_name = self.sanitize_table_name(table_name)
        rows = self.connection.execute(
            f"SELECT * FROM {table_name} LIMIT {limit}"
        ).fetchdf()
        return rows.to_dict(orient="records")

    def get_table_info(self, table_name):
        table_name = self.sanitize_table_name(table_name)
        result = self.connection.execute(
            f"SELECT COUNT(*) FROM {table_name}"
        ).fetchone()
        row_count = result[0]
        columns = self.connection.execute(
            f"DESCRIBE {table_name}"
        ).fetchall()
        column_names = [c[0] for c in columns]
        return {
            "dataset": table_name,
            "rows": row_count,
            "columns": column_names
        }
    def execute_query(self, sql: str):

        result = self.connection.execute(sql)
        
        try:
            df = result.fetchdf()
            return df.to_dict(orient="records")
        
        except Exception:
            return {"status": "success"}

duckdb_manager = DuckDBManager()