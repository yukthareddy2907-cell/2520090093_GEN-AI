# Week 6 Lab: Golden Question Set & Baseline Evaluation (Release v0.1)

Create a 30-question golden evaluation set (`Q001`–`Q030`) with expected answers, scoring keywords, and authoritative documentation sources, then run the first local baseline evaluation against **Llama 3.2** via **Ollama** and label the experiment as **Release `v0.1`**.

---

## Project Structure

```text
week_6/
├── .gitignore            # Excludes .venv/, __pycache__/, *.pyc, and .DS_Store
├── README.md             # Lab documentation, Release v0.1 summary, and findings
├── baseline_results.csv  # Generated evaluation output (30 rows, UTF-8 with BOM)
├── golden_set.json       # 30 curated Gen AI questions with answers, keywords, and sources
├── main.py               # Ollama client, keyword-coverage scorer, and CSV exporter
├── requirements.txt      # Python dependency (requests)
└── sample_output.txt     # Saved full console output from the Release v0.1 run
```

---

## Setup & Execution

### 1. Verify Ollama & Pull Llama 3.2

```powershell
ollama --version
ollama pull llama3.2
```

### 2. Create Environment & Install Dependencies

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 3. Run the Baseline Evaluation

```powershell
python main.py
```

The script calls `http://localhost:11434/api/generate` with `model="llama3.2"`, `stream=False`, and `temperature=0`, scores each response by case-insensitive exact substring coverage over its expected `keywords` (`PASS` if score ≥ 60%, `REVIEW` otherwise, `ERROR` on request failure), and saves results to `baseline_results.csv`.

---

## Release `v0.1` — Baseline Evaluation Summary

Run environment: Windows (CPU), Ollama client `0.40.26`, model `llama3.2:latest` (2.0 GB), Python `3.14.10` (`requests` `2.34.2`), duration `14m53s`.

```text
======================================
BASELINE EVALUATION SUMMARY
======================================
Release Version: v0.1
Model: llama3.2
Total Questions: 30
Successful Responses: 30
Passed Questions: 13
Questions for Review: 17
Failed Requests: 0
Average Keyword Coverage: 49.44 %
Evaluation Date: 2027-01-01 14:14:54.372496

Results saved to: baseline_results.csv

BASELINE RUN COMPLETED!
Release v0.1 created successfully.
```

---

## Per-Question Results (`v0.1`)

| ID | Question | Score | Status | Matched Keywords | Missing Keywords |
| --- | --- | ---: | --- | --- | --- |
| Q001 | What is tokenization in large language models? | 66.67% | PASS | text, tokens | splitting |
| Q002 | What is a token? | 75.0% | PASS | unit, text, word | subword |
| Q003 | What is Byte Pair Encoding? | 50.0% | REVIEW | merges, pairs | subword, frequent |
| Q004 | What is WordPiece tokenization? | 75.0% | PASS | subword, vocabulary, word | pieces |
| Q005 | What is SentencePiece? | 0.0% | REVIEW | — | language-independent, raw text, BPE, Unigram |
| Q006 | What is the difference between BPE and WordPiece? | 100.0% | PASS | subword, BPE, WordPiece, vocabulary | — |
| Q007 | Why can Telugu text produce different token counts from English text? | 50.0% | REVIEW | language, token counts | tokenizer, vocabulary |
| Q008 | What is a token ratio? | 0.0% | REVIEW | — | tokens, words, divided |
| Q009 | What are input tokens? | 75.0% | PASS | input, tokens, context | prompt |
| Q010 | What are output tokens? | 75.0% | PASS | output, tokens, generated | response |
| Q011 | How is LLM API cost calculated? | 0.0% | REVIEW | — | input tokens, output tokens, input rate, output rate |
| Q012 | What is a context window? | 50.0% | REVIEW | context, process | maximum, tokens |
| Q013 | What is a rate limit in an LLM API? | 75.0% | PASS | requests, minute, limit | tokens |
| Q014 | Why is monitoring token usage important? | 50.0% | REVIEW | token usage, monitoring | costs, budgets |
| Q015 | What is autoregressive generation? | 25.0% | REVIEW | generating | one token, previously, context |
| Q016 | What is next-token prediction? | 0.0% | REVIEW | — | probability, next tokens, preceding sequence |
| Q017 | What is a probability distribution in language generation? | 0.0% | REVIEW | — | probabilities, next tokens, summing, one |
| Q018 | What is greedy decoding? | 66.67% | PASS | highest, probability | next token |
| Q019 | What is sampling in text generation? | 25.0% | REVIEW | sampling | probability, distribution, token |
| Q020 | What does temperature do during text generation? | 75.0% | PASS | temperature, probability, distribution | randomness |
| Q021 | What is top-k sampling? | 25.0% | REVIEW | top-k | highest, probabilities, tokens |
| Q022 | What is top-p sampling? | 25.0% | REVIEW | top-p | cumulative, probability, threshold |
| Q023 | What is an embedding in a language model? | 100.0% | PASS | numerical, vector, representation, token | — |
| Q024 | What is a token ID? | 50.0% | REVIEW | identifies, token | integer, vocabulary |
| Q025 | What is the difference between a token ID and an embedding? | 100.0% | PASS | integer, identifier, embedding, vector | — |
| Q026 | What is positional encoding? | 100.0% | PASS | position, order, tokens, sequence | — |
| Q027 | Why does a Transformer need positional information? | 50.0% | REVIEW | positional, different | token order, meanings |
| Q028 | What are sinusoidal positional encodings? | 0.0% | REVIEW | — | sine, cosine, frequencies, positions |
| Q029 | What are Rotary Positional Embeddings? | 25.0% | REVIEW | positional | RoPE, rotating, attention |
| Q030 | What is the role of the Transformer in an autoregressive language model? | 75.0% | PASS | Transformer, attention, token | prediction |

Full raw responses and scoring output are recorded in [baseline_results.csv](baseline_results.csv) and [sample_output.txt](sample_output.txt).

---

## Key Baseline Observations (`v0.1`)

1. **Missing domain context in prompts:** Questions were sent raw with no system prompt, causing ambiguous terms to be answered outside LLM/NLP context:
   - `Q008` (*token ratio*): answered as a stock-option / ESPP financial metric.
   - `Q018` (*greedy decoding*): answered in the context of coding theory (linear codes, Reed-Solomon codes).
   - `Q002` (*token*) and `Q012` (*context window*): split across multiple non-LLM definitions (blockchain/linguistics/archaeology, psychology/neuroscience).
   - `Q015` (*autoregressive generation*): framed primarily around time-series forecasting.
2. **Factual inaccuracies in Llama 3.2:**
   - `Q028` (*sinusoidal positional encodings*): omitted cosine functions, gave an incorrect formula (`sin(1000 * t / d)`), and treated `d` as sequence length instead of embedding dimension.
   - `Q029` (*Rotary Positional Embeddings*): referred to them as `RPE` instead of `RoPE` and gave a generic sinusoidal sum (`sin(2πk/n) + sin(2πk/n+1)`) rather than rotating token representations in attention.
3. **Strict exact-substring keyword metric limitations:**
   - Conceptually relevant responses such as `Q016` (*next-token prediction*) and `Q017` (*probability distribution*) scored `0.0%` because they paraphrased keywords rather than repeating exact substrings (e.g., `"next token"` vs. `"next tokens"`, `"likelihood"` vs. `"probabilities"`).
   - Adding a concise LLM-domain system prompt and upgrading from pure substring matching to semantic or rubric-based evaluation are natural next steps after `v0.1`.
