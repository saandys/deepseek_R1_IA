from fastapi import FastAPI
import requests

app = FastAPI()
OLLAMA_URL = "http://localhost:11434/api/generate"

@app.post("/summarize/")

def summarize_text(text):
        payload = {
            "model": "deepseek-r1",
            "prompt": f"Summarize the following text in **one sentence**:\n\n{text}",
            "stream": False # la respuesta se devolverá en un solo lote
        }
        response = requests.post(OLLAMA_URL, json=payload)
        return response.json().get("response", "No summary generated.")
        
#Run with: uvicorn app:app --reload
        