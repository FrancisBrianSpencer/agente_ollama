from pathlib import Path
from fastapi import APIRouter, UploadFile, File
from app.analytics.duckdb_manager import DuckDBManager
from app.ingestion.upload_service import UploadService
from app.ingestion.metadata_service import MetadataService
import re

router = APIRouter(prefix='/datasets', tags=['datasets'])
duckdb_manager = DuckDBManager()

@router.get('/')
def list_datasets():
    return {'datasets': duckdb_manager.list_tables()}

@router.get("/{dataset}")
async def get_dataset(dataset: str):
    return duckdb_manager.get_table_info(dataset)

@router.get("/{dataset}/preview")
async def preview_dataset(dataset: str):

    return duckdb_manager.preview_table(dataset)

@router.post('/upload')
async def upload_dataset(file: UploadFile = File(...)):
    upload_path = f'/uploads/{file.filename}'
    with open(upload_path,'wb') as buffer:
        buffer.write(await file.read())

    dataset_name = re.sub(
    r"[^a-zA-Z0-9_]",
    "_",Path(file.filename).stem).lower()
    df = UploadService.read_file(upload_path)

    parquet_path = f'/data/parquet/{dataset_name}.parquet'
    UploadService.save_parquet(df, parquet_path)

    duckdb_manager.register_parquet(dataset_name, parquet_path)
    metadata = MetadataService.save(dataset_name, df)

    return {'status':'success','metadata':metadata}
