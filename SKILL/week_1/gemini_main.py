import os
from dotenv import load_dotenv
from google import genai

# Step 1: Load API key from .env
load_dotenv()

# Step 2: Read Gemini API key
api_key = os.getenv("GEMINI_API_KEY")
if not api_key or api_key == "your_actual_gemini_api_key":
    raise ValueError("Gemini API key not found! Check that .env contains GEMINI_API_KEY=your_key.")

# Step 3: Initialize Gemini client
client = genai.Client(api_key=api_key)

# Step 4: Make first LLM call (with fallback in case of high demand)
models_to_try = ["gemini-3.8-flash", "gemini-3.5-flash"]
response = None
for model_name in models_to_try:
    try:
        response = client.models.generate_content(
            model=model_name,
            contents="What is Artificial Intelligence? Explain in simple words."
        )
        break
    except Exception as e:
        if "503" in str(e) or "UNAVAILABLE" in str(e):
            continue
        raise e

# Step 5: Display response
print("\nLLM Response:")
if response:
    print(response.text)
