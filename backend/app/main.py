from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.chat import router as chat_router
from app.api.datasets import router as datasets_router
from app.api.query import router as query_router

app = FastAPI(
    title="Agente Reportador"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {
        "service": "Agente Reportador",
        "status": "online"
    }

app.include_router(chat_router)
app.include_router(datasets_router)
app.include_router(query_router)