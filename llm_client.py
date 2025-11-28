# llm_client.py
import requests

def call_llm(prompt, model="mistral"):
    url = "http://localhost:11434/api/generate"

    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(url, json=payload)
    data = response.json()

    # Debug print
    print("\n🔍 RAW OLLAMA OUTPUT:", data, "\n")

    if "response" in data:
        return data["response"]
    else:
        return "LLM Error: No response generated."
