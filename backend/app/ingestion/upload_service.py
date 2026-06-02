from pathlib import Path
import polars as pl

class UploadService:
    @staticmethod
    def read_file(file_path:str):
        ext = Path(file_path).suffix.lower()
        if ext == '.csv':
            return pl.read_csv(file_path)
        if ext == '.xlsx':
            return pl.read_excel(file_path)
        raise ValueError(f'Formato no soportado: {ext}')

    @staticmethod
    def save_parquet(df, parquet_path:str):
        df.write_parquet(parquet_path)
