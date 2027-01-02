# Week 3 Lab: LLM Monitoring, Retry Logic & MongoDB Usage Logging

Extend the provider-agnostic LLM client (**Google Gemini** & **Ollama**) with latency measurement, token and cost estimation, exponential-backoff retries for transient errors, and persistent usage logging to **MongoDB**.

---

## Project Structure

```text
week_3/
├── .gitignore          # Excludes .venv/, .env, __pycache__/, *.pyc, .pytest_cache/, and .DS_Store
├── README.md           # Lab documentation, setup instructions, and script overview
├── encode_password.py  # Utility to URL-encode MongoDB passwords with special characters
├── llm_client.py       # LLMProvider ABC, GeminiProvider, OllamaProvider, and LLMClient with retries & metrics
├── main.py             # Interactive CLI to choose gemini or ollama, query, and log usage
├── requirements.txt    # Python dependencies (python-dotenv, google-genai, requests, pymongo, pytest)
├── test_client.py      # Unit test for LLMClient using FakeProvider and FakeLogger
├── test_mongodb.py     # Script to verify MongoDB connectivity and count logged documents
└── usage_logger.py     # MongoDB UsageLogger writing records to llm_monitoring.api_usage
```

---

## Setup & Execution

### 1. Create Environment & Install Dependencies

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. Configure Environment Variables

Create a `.env` file inside `week_3/` (already ignored by `.gitignore`):

```env
GEMINI_API_KEY=your_actual_gemini_api_key
MONGODB_URI=your_mongodb_connection_string

# Optional: override the default Gemini model (defaults to gemini-3.5-flash-lite if gemini-2.5-flash or empty)
# GEMINI_MODEL=gemini-3.5-flash-lite

# Optional: pricing rates (USD per 1M tokens) used for Gemini cost estimation
# GEMINI_INPUT_PRICE_PER_MILLION=0
# GEMINI_OUTPUT_PRICE_PER_MILLION=0
```

If your MongoDB password contains special characters, encode it first:

```powershell
python encode_password.py
```

For local inference with **Ollama**, ensure Ollama is running on `http://localhost:11434` with `llama3.2`:

```powershell
ollama pull llama3.2
```

### 3. Verify MongoDB Connection

```powershell
python test_mongodb.py
```

### 4. Run the CLI

```powershell
python main.py
```

When prompted, enter `gemini` or `ollama`, then enter your question. Latency, token counts, and estimated cost are printed to stdout and logged to MongoDB (`llm_monitoring.api_usage`).

### 5. Run Unit Tests

```powershell
python -m unittest test_client.py
```

Or with `pytest`:

```powershell
pytest test_client.py
```

---

## File Overview

- **`llm_client.py`**: Defines `LLMResult`, the abstract `LLMProvider` base class, `GeminiProvider` (using `google-genai`, `HttpOptions(timeout=60000)`), `OllamaProvider` (calling `http://localhost:11434/api/generate` with `llama3.2`, `stream=False`, `timeout=(5, 60)`), and `LLMClient` with latency tracking, Gemini cost estimation, retry logic (up to 3 attempts with exponential backoff for transient errors), and usage logging for both succeeded and failed calls.
- **`usage_logger.py`**: Connects to MongoDB via `MONGODB_URI`, verifies connectivity with `ping`, inserts timestamped UTC usage records into `llm_monitoring.api_usage`, and retries failed writes up to 3 times with exponential backoff.
- **`main.py`**: Loads `.env` (`override=True`), initializes `UsageLogger`, prompts the user to select `gemini` or `ollama`, invokes `LLMClient`, prints the response, and closes the logger in a `finally` block.
- **`test_client.py`**: Uses `unittest` with `FakeProvider` and `FakeLogger` stubs to test `LLMClient.generate(...)` and verify token/status logging without external API or database calls.
- **`test_mongodb.py`**: Pings MongoDB using `MONGODB_URI` and prints the current document count in `llm_monitoring.api_usage`.
- **`encode_password.py`**: Uses `urllib.parse.quote_plus` to URL-encode passwords for MongoDB connection URIs.
