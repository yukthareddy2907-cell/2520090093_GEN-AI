import os
from dotenv import load_dotenv
from openai import OpenAI

# Step 1: Load variables from the .env file
load_dotenv()

# Step 2: Read the API key securely from the environment
api_key = os.getenv("OPENAI_API_KEY")
if not api_key or api_key == "your_actual_openai_api_key":
    raise ValueError(
        "OPENAI_API_KEY was not found. Check that .env exists "
        "and contains OPENAI_API_KEY=your_key."
    )

# Step 3: Create the OpenAI client
client = OpenAI(api_key=api_key)

# Step 4: Send a prompt to the model
# (If gpt-5.5 is not available on your account, change model to gpt-4o-mini or gpt-4o)
model_name = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

try:
    response = client.responses.create(
        model=model_name,
        input="What is Artificial Intelligence? Explain in simple words."
    )
    print("\nLLM Response:")
    print(response.output_text)
except Exception:
    # Standard Chat Completions fallback
    response = client.chat.completions.create(
        model=model_name,
        messages=[
            {"role": "user", "content": "What is Artificial Intelligence? Explain in simple words."}
        ]
    )
    print("\nLLM Response:")
    print(response.choices[0].message.content)
