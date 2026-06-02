from fastapi import APIRouter
from app.models.query import SQLQuery
from app.analytics.query_service import query_service

router = APIRouter(prefix="/query", tags=["query"])

@router.post("/")
async def execute_query(query: SQLQuery):
    result = query_service.execute_sql(
        query.sql
    )

    return result
