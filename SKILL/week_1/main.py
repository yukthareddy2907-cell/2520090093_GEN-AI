import os
from dotenv import load_dotenv

# Step 1: Load variables from the .env file
load_dotenv()

# Step 2: Read API keys
openai_key = os.getenv("OPENAI_API_KEY")
gemini_key = os.getenv("GEMINI_API_KEY")

has_openai = openai_key and openai_key.strip() and openai_key != "your_actual_openai_api_key"
has_gemini = gemini_key and gemini_key.strip() and gemini_key != "your_actual_gemini_api_key"

if has_openai:
    from openai import OpenAI

    print("Connecting using OpenAI API...")
    client = OpenAI(api_key=openai_key)
    model_name = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    try:
        response = client.responses.create(
            model=model_name,
            input="What is Artificial Intelligence? Explain in simple words."
        )
        print("\nLLM Response:")
        print(response.output_text)
    except Exception:
        # Fallback to standard chat completions
        response = client.chat.completions.create(
            model=model_name,
            messages=[
                {"role": "user", "content": "What is Artificial Intelligence? Explain in simple words."}
            ]
        )
        print("\nLLM Response:")
        print(response.choices[0].message.content)

elif has_gemini:
    from google import genai

    print("Connecting using Google Gemini API...")
    client = genai.Client(api_key=gemini_key)
    
    # Try gemini-3.8-flash (lab model), with automatic fallback if Google servers experience high demand spikes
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

    if response:
        print("\nLLM Response:")
        print(response.text)
    else:
        raise RuntimeError("Failed to generate response. Please try again.")

else:
    raise ValueError(
        "API key was not found!\n"
        "Please open .env and set your API key:\n"
        "  OPENAI_API_KEY=your_actual_openai_api_key\n"
        "or\n"
        "  GEMINI_API_KEY=your_actual_gemini_api_key"
    )
