# Week 6 Baseline Evaluation — Release v0.1

## Experiment Metadata

| Field | Value |
| --- | --- |
| Release Version | `v0.1` |
| Model | `llama3.2` (`llama3.2:latest`, 2.0 GB) |
| Ollama Version | `0.40.26` |
| Python Version | `3.14.10` (`requests` `2.34.2`) |
| Endpoint | `http://localhost:11434/api/generate` (`temperature: 0`, `stream: false`) |
| Execution Mode | Local CPU (`100% CPU`) |
| Duration | `14m53s` |
| Evaluation Date | `2027-01-01 14:14:54` |
| Input Dataset | `golden_set.json` (30 questions) |
| Output File | `baseline_results.csv` |

## Baseline Summary

- **Total Questions:** 30
- **Successful Responses:** 30
- **Passed Questions (`>= 60%`):** 13 (43.33%)
- **Questions for Review (`< 60%`):** 17 (56.67%)
- **Failed Requests:** 0
- **Average Keyword Coverage:** **49.44%**

## Per-Question Results

| ID | Score (%) | Status | Matched Keywords | Missing Keywords |
| --- | ---: | --- | --- | --- |
| Q001 | 66.67 | PASS | text, tokens | splitting |
| Q002 | 75.00 | PASS | unit, text, word | subword |
| Q003 | 50.00 | REVIEW | merges, pairs | subword, frequent |
| Q004 | 75.00 | PASS | subword, vocabulary, word | pieces |
| Q005 | 0.00 | REVIEW | *(none)* | language-independent, raw text, BPE, Unigram |
| Q006 | 100.00 | PASS | subword, BPE, WordPiece, vocabulary | *(none)* |
| Q007 | 50.00 | REVIEW | language, token counts | tokenizer, vocabulary |
| Q008 | 0.00 | REVIEW | *(none)* | tokens, words, divided |
| Q009 | 75.00 | PASS | input, tokens, context | prompt |
| Q010 | 75.00 | PASS | output, tokens, generated | response |
| Q011 | 0.00 | REVIEW | *(none)* | input tokens, output tokens, input rate, output rate |
| Q012 | 50.00 | REVIEW | context, process | maximum, tokens |
| Q013 | 75.00 | PASS | requests, minute, limit | tokens |
| Q014 | 50.00 | REVIEW | token usage, monitoring | costs, budgets |
| Q015 | 25.00 | REVIEW | generating | one token, previously, context |
| Q016 | 0.00 | REVIEW | *(none)* | probability, next tokens, preceding sequence |
| Q017 | 0.00 | REVIEW | *(none)* | probabilities, next tokens, summing, one |
| Q018 | 66.67 | PASS | highest, probability | next token |
| Q019 | 25.00 | REVIEW | sampling | probability, distribution, token |
| Q020 | 75.00 | PASS | temperature, probability, distribution | randomness |
| Q021 | 25.00 | REVIEW | top-k | highest, probabilities, tokens |
| Q022 | 25.00 | REVIEW | top-p | cumulative, probability, threshold |
| Q023 | 100.00 | PASS | numerical, vector, representation, token | *(none)* |
| Q024 | 50.00 | REVIEW | identifies, token | integer, vocabulary |
| Q025 | 100.00 | PASS | integer, identifier, embedding, vector | *(none)* |
| Q026 | 100.00 | PASS | position, order, tokens, sequence | *(none)* |
| Q027 | 50.00 | REVIEW | positional, different | token order, meanings |
| Q028 | 0.00 | REVIEW | *(none)* | sine, cosine, frequencies, positions |
| Q029 | 25.00 | REVIEW | positional | RoPE, rotating, attention |
| Q030 | 75.00 | PASS | Transformer, attention, token | prediction |

## Key Observations (v0.1 Baseline)

1. **Perfect 100% keyword matches (4 questions):** `Q006`, `Q023`, `Q025`, `Q026`.
2. **Zero-score questions (6 questions):** `Q005`, `Q008`, `Q011`, `Q016`, `Q017`, `Q028`.
   - `Q008` (*"What is a token ratio?"*) drifted into a financial/stock-options definition because no NLP/LLM context was supplied in the prompt.
   - `Q016` (*next-token prediction*) and `Q017` (*probability distribution*) gave conceptually relevant opening answers, showing a limitation of strict exact-substring keyword matching (e.g., singular/plural or phrasing differences).
3. **Factual drift to watch in future iterations:** `Q029` (*Rotary Positional Embeddings*) confused RoPE with a generic sinusoidal formula (`sin(2πk/n) + sin(2πk/n+1)`) rather than explaining vector rotation in attention.
4. **Reproducibility note:** Run `pip install -r requirements.txt` (not `pip install requirements.py` as printed in the handout), then `python main.py` with Ollama serving `llama3.2`.
