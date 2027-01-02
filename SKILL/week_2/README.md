# Week 2 Lab: Provider-Agnostic LLM Client (Gemini & Ollama)

Build a modular, provider-agnostic LLM client using an abstract `LLMProvider` interface so you can switch seamlessly between a cloud provider (**Google Gemini**) and a local provider (**Ollama**), along with a unit test using a fake provider.

---

## Project Structure

```text
week_2/
├── .gitignore        # Excludes .venv/, .env, __pycache__/, *.pyc, .pytest_cache/, and .DS_Store
├── README.md         # Lab documentation, setup instructions, and script overview
├── llm_client.py     # LLMProvider ABC, GeminiProvider, OllamaProvider, and LLMClient
├── main.py           # Interactive CLI to choose gemini or ollama and ask a question
├── requirements.txt  # Python dependencies (python-dotenv, pytest, google-genai, requests)
└── test_client.py    # Unit test for LLMClient using a FakeProvider
```

---

## Setup & Execution

### 1. Create Environment & Install Dependencies

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. Configure Provider

- **Google Gemini**: Create a `.env` file inside `week_2/` (already ignored by `.gitignore`):

```env
GEMINI_API_KEY=your_actual_gemini_api_key
# Optional: override the default Gemini model (defaults to gemini-2.5-flash)
# GEMINI_MODEL=gemini-2.5-flash
```

- **Ollama (local)**: Ensure Ollama is running locally on `http://localhost:11434` with the `llama3.2` model available:

```powershell
ollama pull llama3.2
```

### 3. Run the CLI

```powershell
python main.py
```

When prompted, enter `gemini` or `ollama`, then enter your question.

### 4. Run Unit Tests

```powershell
python -m unittest test_client.py
```

Or with `pytest`:

```powershell
pytest test_client.py
```

---

## File Overview

- **`llm_client.py`**: Defines the abstract `LLMProvider` base class, `GeminiProvider` (using `google-genai`, defaulting to `GEMINI_MODEL` or `gemini-2.5-flash`), `OllamaProvider` (calling `http://localhost:11434/api/generate` with `llama3.2`, `stream=False`, and `timeout=120`), and the `LLMClient` wrapper.
- **`main.py`**: Loads `.env` with `python-dotenv`, prompts the user to select `gemini` or `ollama`, instantiates `LLMClient` with the chosen provider, reads a prompt from stdin, and prints the response.
- **`test_client.py`**: Uses `unittest` and a `FakeProvider` stub to verify `LLMClient.generate(...)` without making external API calls.
