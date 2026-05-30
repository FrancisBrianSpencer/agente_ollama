import os, requests

def ask_model(prompt:str):
    response = requests.post(
        f"{os.getenv('OLLAMA_URL')}/api/generate",
        json={
            "model": os.getenv("MODEL_NAME"),
            "prompt": prompt,
            "stream": False
        },
        timeout=300
    )
    response.raise_for_status()
    return response.json()["response"]