
import os
from dotenv import load_dotenv
from google import genai

load_dotenv(override=True)

api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_GEN_MODEL")

if not api_key:
    raise ValueError("GEMINI_API_KEY missing!")

if not model:
    raise ValueError("GEMINI_GEN_MODEL missing!")

client = genai.Client(api_key="")

response = client.models.generate_content(
    model=model,
    contents="Reply only: Gemini connection successful."
)

print("Gemini connection successful!")
print(response.text)
