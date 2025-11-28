from google import genai
import os

# YOUR API KEY HERE
api_key = "AIzaSyDVh8n8io5ySkCLJf-1GATz35Uc0CDWnMY"

client = genai.Client(api_key=api_key)

models = client.models.list()

print("=== MODELS THAT SUPPORT generateContent ===")
for m in models:
    if "generateContent" in m.supported_actions:
        print(m.name)
