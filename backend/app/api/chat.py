from fastapi import APIRouter
from pydantic import BaseModel
from app.ai.ollama_client import ask_model

router = APIRouter()

class ChatRequest(BaseModel):
    prompt: str

@router.get("/health")
def health():
    return {"status":"ok"}

@router.post("/chat")
def chat(request: ChatRequest):
    return {"response": ask_model(request.prompt)}