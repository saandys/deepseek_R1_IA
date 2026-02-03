import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

def query_deepseek(prompt):
        payload = {
            "model": "deepseek-r1",
            "prompt": prompt,
            "stream": False # la resùesta se devolverá en un solo lote
        }

        response = requests.post(OLLAMA_URL, json=payload)

        if response.status_code == 200:
            return response.json().get("response", "No output generated.")
        else:
            return f"Error: {response.text}"


# Test model
test_prompt = "summarise: The impact of AI in business is profound, enabling automation and enhancing decision-making."
print(query_deepseek(test_prompt))