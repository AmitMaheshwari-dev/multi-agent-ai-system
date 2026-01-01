from google import genai
import os
from config import get_env

client = genai.Client(api_key=get_env("GEMINI_API_KEY"))

print("\nAvailable Gemini models:\n")

for model in client.models.list():
    if "generateContent" in model.supported_actions:
        print(model.name)
