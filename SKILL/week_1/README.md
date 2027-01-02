# Week 1 Lab: First LLM API Call (OpenAI & Google Gemini)

Set up a Python virtual environment, load API credentials securely from a `.env` file using `python-dotenv`, and make your first LLM API call to explain Artificial Intelligence in simple words using either **OpenAI** or **Google Gemini**.

---

## Project Structure

```text
week_1/
├── .gitignore        # Excludes .venv/, .env, __pycache__/, .pytest_cache/, and powershell.cmd
├── README.md         # Lab documentation, setup instructions, and script overview
├── gemini_main.py    # Standalone Google Gemini API call script
├── main.py           # Auto-selecting script (prefers OpenAI, falls back to Gemini)
├── openai_main.py    # Standalone OpenAI API call script
└── requirements.txt  # Python dependencies (pytest, openai, python-dotenv, google-genai)
```

---

## Setup & Execution

### 1. Create Environment & Install Dependencies

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. Configure API Keys (`.env`)

Create a `.env` file inside `week_1/` (already ignored by `.gitignore`) and set at least one API key:

```env
OPENAI_API_KEY=your_actual_openai_api_key
# Optional: override the default OpenAI model (defaults to gpt-4o-mini)
# OPENAI_MODEL=gpt-4o-mini

GEMINI_API_KEY=your_actual_gemini_api_key
```

### 3. Run the Scripts

```powershell
# Auto-selects OpenAI if OPENAI_API_KEY is set, otherwise uses Gemini
python main.py

# Or run a specific provider directly
python openai_main.py
python gemini_main.py
```

---

## Script Overview

- **`main.py`**: Loads `.env`, checks for `OPENAI_API_KEY` first (calling the Responses API with `OPENAI_MODEL`, defaulting to `gpt-4o-mini`, and falling back to Chat Completions), and otherwise uses `GEMINI_API_KEY` (calling `gemini-3.8-flash` with fallback to `gemini-3.5-flash` on `503`/`UNAVAILABLE` errors). Raises a `ValueError` if neither key is configured.
- **`openai_main.py`**: Standalone OpenAI client that reads `OPENAI_API_KEY` and `OPENAI_MODEL` (default `gpt-4o-mini`), tries `client.responses.create(...)`, and falls back to `client.chat.completions.create(...)`.
- **`gemini_main.py`**: Standalone Google Gemini client using `google-genai` that reads `GEMINI_API_KEY` and tries `gemini-3.8-flash` with fallback to `gemini-3.5-flash` on `503`/`UNAVAILABLE` errors.
