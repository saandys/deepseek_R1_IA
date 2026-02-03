# 📝 Summarizer Project

Este proyecto es una **aplicación de resúmenes de texto impulsada por IA** que envía un prompt a **DeepSeek AI** (`deepseek-r1`) para generar un resumen conciso de cualquier texto que se le pase. Se ofrece una **interfaz web interactiva** mediante **Gradio** y permite probar el modelo localmente o a través de una URL pública temporal.

---

## ⚡ Funcionalidad

- Envía un texto a DeepSeek AI usando la API local (`http://localhost:11434/api/generate`).  
- Solicita al modelo `deepseek-r1` que genere un **resumen en una sola oración**.  
- Devuelve la respuesta directamente en la interfaz de Gradio.  
- Permite probar textos largos de forma rápida y sencilla.

---

## 🛠 Tecnologías utilizadas

- **Python**  
- **Gradio**: para la interfaz web interactiva.  
- **Requests**: para interactuar con la API de DeepSeek.  
- **DeepSeek AI Models**:  
  - `deepseek-r1`  
  - `deepseek-r1_1.5b`  

---

## 💻 Instalación

Clona el repositorio y prepara tu entorno:

```bash
# Clonar repositorio
git clone https://github.com/usuario/proyecto.git

# Entrar al directorio
cd Project1-Summarizer

# Instalar dependencias
python -m pip install fastapi uvicorn gradio requests

*Asegúrate de tener Python 3.8+ instalado y pip actualizado antes de instalar las dependencias.
``` 
---
## 🚀 Ejecución

```bash
python text_summarizer.py
``` 
Esto lanzará Gradio y generará:

- Una URL local (por ejemplo `http://127.0.0.1:7860`)

- Una URL pública temporal compartible durante una semana

- Abre la URL en tu navegador para usar la aplicación.
---
## 📦 Uso
1. Ingresa un texto largo en el cuadro de texto.

2. Presiona Submit / Enter.

3. DeepSeek AI generará un resumen en una sola oración que aparecerá en la caja de salida.


**Ejemplo de texto de prueba:**
```text
Artificial Intelligence is transforming industries across the world. AI models like DeepSeek-R1 enable businesses to automate tasks,
analyze large datasets, and enhance productivity. With advancements in AI, applications range from virtual assistants to predictive analytics
and personalized recommendations.
```

Salida esperada:

```
AI models like DeepSeek-R1 help automate tasks and analyze data, boosting productivity across industries.
```
---
# 🧩 Estructura del proyecto


```
Project1-Summarizer/
│
├─ text_summarizer.py       # Código principal con la función summarize_text y la interfaz Gradio
├─ README.md                # Este archivo
├─ requirements.txt         # Dependencias (opcional)
└─ ...                      # Otros archivos relacionados
```
## 📌 Explicación del código principal

``` python
import requests
import gradio as gr

OLLAMA_URL = "http://localhost:11434/api/generate"

def summarize_text(text):
    """
    Envía un prompt a DeepSeek AI para resumir un texto en una sola oración.
    """
    payload = {
        "model": "deepseek-r1",
        "prompt": f"Summarize the following text in **one sentence**:\n\n{text}",
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)

    if response.status_code == 200:
        return response.json().get("response", "No summary generated.")
    else:
        return f"Error: {response.text}"

## Interfaz de Gradio
interface = gr.Interface(
    fn=summarize_text,
    inputs=gr.Textbox(lines=10, placeholder="Enter text to summarize"),
    outputs=gr.Textbox(label="Summarized Text"),
    title="AI-Powered Text Summarizer",
    description="Enter a long text and DeepSeek AI will generate a concise summary."
)

if __name__ == "__main__":
    interface.launch(share=True)

```
`OLLAMA_URL`: URL local donde se ejecuta DeepSeek AI.

`summarize_text`: función que construye el prompt y envía la petición POST a la API.

`gr.Interface`: crea la interfaz web con entrada de texto y salida de texto resumido.

`interface.launch(share=True)`: permite ejecutar y compartir la interfaz con otros vía URL temporal.

---
# 📜 Licencia

Este proyecto está bajo MIT License. Revisa el archivo LICENSE para más detalles.