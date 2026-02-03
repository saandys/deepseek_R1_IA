import requests
import gradio as gr

OLLAMA_URL = "http://localhost:11434/api/generate"

def summarize_text(text):
        """
        Uses DeepSeek AI to summarize a given text
        """

        payload = {
            "model": "deepseek-r1",
            "prompt": f"Summarize the following text in **one sentence**:\n\n{text}",
            "stream": False # la respuesta se devolverá en un solo lote
        }

        response = requests.post(OLLAMA_URL, json=payload)

        if response.status_code == 200:
            return response.json().get("response", "No summary generated.")
        else:
            return f"Error: {response.text}"
        
# Create Gradio interface
interface = gr.Interface(
     fn=summarize_text,
     inputs=gr.Textbox(lines=10, placeholder="Enter text to summarize"),
     outputs=gr.Textbox(label="Summarixed Text"),
     title="AI-Powered Text Summarizer",
     description="Enter a long text and DeepSeek AI will generate a concise summary."
)

if __name__ == "__main__":
    interface.launch(share=True)

# #Test Summarization
# if __name__ == "__main__":
#     sample_text =  sample_text = """
#     Artificial Intelligence is transforming industries across the world. AI models like DeepSeek-R1 enable businesses to automate tasks,
#     analyze large datasets, and enhance productivity. With advancements in AI, applications range from virtual assistants to predictive analytics
#     and personalized recommendations.
#     """

#     print("### Summary ###")
#     print(summarize_text(sample_text))

