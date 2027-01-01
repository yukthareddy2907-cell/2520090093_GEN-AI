# Week 4 - Tokenizer Lab: Comparison of BPE, WordPiece, and SentencePiece Tokenizers

**Languages Evaluated**: English · Telugu · Hindi  
**Workspace**: `c:\Users\Yuktha\Desktop\GEN-AI\Week-4`

---

## 1. Aim
To implement and compare three subword tokenization approaches—**Byte Pair Encoding (BPE)**, **WordPiece**, and **SentencePiece**—using English, Telugu, and Hindi text, and observe how each tokenizer splits text into tokens and how many tokens are produced.

---

## 2. Models & Tokenizers Used
| Approach | Model Name | Pretrained Hugging Face Identifier | Vocabulary / Special Features |
| :--- | :--- | :--- | :--- |
| **BPE** | GPT-2 | `gpt2` | Byte-level BPE, primarily English training data |
| **WordPiece** | Multilingual BERT | `bert-base-multilingual-cased` | Learned subword vocabulary with `##` prefix for continuations, covers 104 languages |
| **SentencePiece** | XLM-RoBERTa | `xlm-roberta-base` | Language-independent subword framework using BPE with meta-symbol ` `, 100 languages |

---

## 3. Project Structure
```text
Week-4/
├── requirements.txt         # Package dependencies (transformers, sentencepiece)
├── tokenizer_comparison.py  # Python program executing tokenization comparisons
└── README.md                # Lab documentation, results, and Viva Q&A
```

---

## 4. Execution Output

### Language 1: English
**Input Text**: `"Artificial Intelligence is changing the world."`

#### BPE - GPT-2
- **Tokens**: `['Art', 'ificial', 'ĠIntelligence', 'Ġis', 'Ġchanging', 'Ġthe', 'Ġworld', '.']`
- **Token IDs**: `[8001, 9542, 9345, 318, 5609, 262, 995, 13]`
- **Token count**: `8`

#### WordPiece - Multilingual BERT
- **Tokens**: `['[CLS]', 'Arti', '##ficial', 'Intelligence', 'is', 'changing', 'the', 'world', '.', '[SEP]']`
- **Token IDs**: `[101, 90841, 69229, 28854, 10124, 43068, 10105, 11356, 119, 102]`
- **Token count**: `10` *(includes special tokens `[CLS]` and `[SEP]`)*

#### SentencePiece - XLM-R
- **Tokens**: `['<s>', ' Artificial', ' Intelligence', ' is', ' changing', ' the', ' world', '.', '</s>']`
- **Token IDs**: `[0, 231996, 157075, 83, 151134, 70, 8999, 5, 2]`
- **Token count**: `9` *(includes special tokens `<s>` and `</s>`)*

---

### Language 2: Telugu
**Input Text**: `"కృత్రిమ మేధస్సు ప్రపంచాన్ని మారుస్తోంది."`

#### BPE - GPT-2
- **Tokens**: `['à', '°', 'ķ', 'à', '±', 'ĥ', 'à', '°', '¤', 'à', '±', 'į', 'à', '°', '°', 'à', '°', '¿', 'à', '°', '®', 'Ġ', 'à', '°', '®', 'à', '±', 'ĩ', 'à', '°', '§', 'à', '°', '¸', 'à', '±', 'į', 'à', '°', '¸', 'à', '±', 'ģ', 'Ġ', 'à', '°', 'ª', 'à', '±', 'į', 'à', '°', '°', 'à', '°', 'ª', 'à', '°', 'Ĥ', 'à', '°', 'ļ', 'à', '°', '¾', 'à', '°', '¨', 'à', '±', 'į', 'à', '°', '¨', 'à', '°', '¿', 'Ġ', 'à', '°', '®', 'à', '°', '¾', 'à', '°', '°', 'à', '±', 'ģ', 'à', '°', '¸', 'à', '±', 'į', 'à', '°', '¤', 'à', '±', 'ĭ', 'à', '°', 'Ĥ', 'à', '°', '¦', 'à', '°', '¿', '.']`
- **Token IDs**: `[156, 108, 243, 156, 109, 225, 156, 108, 97, 156, 109, 235, 156, 108, 108, 156, 108, 123, 156, 108, 106, 220, 156, 108, 106, 156, 109, 229, 156, 108, 100, 156, 108, 116, 156, 109, 235, 156, 108, 116, 156, 109, 223, 220, 156, 108, 103, 156, 109, 235, 156, 108, 108, 156, 108, 103, 156, 108, 224, 156, 108, 248, 156, 108, 122, 156, 108, 101, 156, 109, 235, 156, 108, 101, 156, 108, 123, 220, 156, 108, 106, 156, 108, 122, 156, 108, 108, 156, 109, 223, 156, 108, 116, 156, 109, 235, 156, 108, 97, 156, 109, 233, 156, 108, 224, 156, 108, 99, 156, 108, 123, 13]`
- **Token count**: `112`

#### WordPiece - Multilingual BERT
- **Tokens**: `['[CLS]', 'క', '##ృ', '##త్రి', '##మ', 'మ', '##ే', '##ధ', '##స్', '##సు', 'ప్రపంచ', '##ాన్ని', 'మ', '##ారు', '##స్', '##తోంది', '.', '[SEP]']`
- **Token IDs**: `[101, 1201, 111339, 88046, 24696, 1224, 17729, 99288, 15370, 39179, 94504, 23769, 1224, 27374, 15370, 68450, 119, 102]`
- **Token count**: `18`

#### SentencePiece - XLM-R
- **Tokens**: `['<s>', ' ', 'కృత', '్రి', 'మ', ' మే', 'ధ', 'స్సు', ' ప్రపంచ', 'ాన్ని', ' మారు', 'స్తోంది', '.', '</s>']`
- **Token IDs**: `[0, 6, 151424, 91445, 3071, 22290, 11600, 129461, 86457, 6258, 169610, 104528, 5, 2]`
- **Token count**: `14`

---

### Language 3: Hindi
**Input Text**: `"कृत्रिम बुद्धिमत्ता दुनिया को बदल रही है।"`

#### BPE - GPT-2
- **Tokens**: `['à¤', 'ķ', 'à¥', 'ĥ', 'à¤', '¤', 'à¥', 'į', 'à¤', '°', 'à¤', '¿', 'à¤', '®', 'Ġà¤', '¬', 'à¥', 'ģ', 'à¤', '¦', 'à¥', 'į', 'à¤', '§', 'à¤', '¿', 'à¤', '®', 'à¤', '¤', 'à¥', 'į', 'à¤', '¤', 'à¤¾', 'Ġà¤', '¦', 'à¥', 'ģ', 'à¤', '¨', 'à¤', '¿', 'à¤', '¯', 'à¤¾', 'Ġà¤', 'ķ', 'à¥', 'ĭ', 'Ġà¤', '¬', 'à¤', '¦', 'à¤', '²', 'Ġà¤', '°', 'à¤', '¹', 'à¥', 'Ģ', 'Ġà¤', '¹', 'à¥', 'Ī', 'à¥', '¤']`
- **Token IDs**: `[11976, 243, 24231, 225, 11976, 97, 24231, 235, 11976, 108, 11976, 123, 11976, 106, 28225, 105, 24231, 223, 11976, 99, 24231, 235, 11976, 100, 11976, 123, 11976, 106, 11976, 97, 24231, 235, 11976, 97, 48077, 28225, 99, 24231, 223, 11976, 101, 11976, 123, 11976, 107, 48077, 28225, 243, 24231, 233, 28225, 105, 11976, 99, 11976, 110, 28225, 108, 11976, 117, 24231, 222, 28225, 117, 24231, 230, 24231, 97]`
- **Token count**: `68`

#### WordPiece - Multilingual BERT
- **Tokens**: `['[CLS]', 'क', '##ृत', '##्र', '##िम', 'ब', '##ुद्ध', '##िम', '##त्ता', 'दुनिया', 'को', 'ब', '##दल', 'रही', 'है', '।', '[SEP]']`
- **Token IDs**: `[101, 865, 37500, 18321, 50419, 887, 48010, 50419, 94034, 83874, 11267, 887, 99989, 57203, 10569, 920, 102]`
- **Token count**: `17`

#### SentencePiece - XLM-R
- **Tokens**: `['<s>', ' कृत', '्रि', 'म', ' बुद्धि', 'म', 'त्ता', ' दुनिया', ' को', ' बदल', ' रही', ' है', '।', '</s>']`
- **Token IDs**: `[0, 74707, 97885, 1920, 105202, 1920, 54297, 29405, 629, 14512, 8906, 460, 125, 2]`
- **Token count**: `14`

---

## 5. Summary Token Count Comparison Table

| Language | Input Character Count | BPE (GPT-2) | WordPiece (mBERT) | SentencePiece (XLM-R) |
| :--- | :--- | :--- | :--- | :--- |
| **English** | 46 | **8** | 10 *(8 text + 2 special)* | 9 *(7 text + 2 special)* |
| **Telugu** | 38 | **112** (Massive token explosion) | **18** *(16 text + 2 special)* | **14** *(12 text + 2 special)* |
| **Hindi** | 39 | **68** (Token explosion) | **17** *(15 text + 2 special)* | **14** *(12 text + 2 special)* |

---

## 6. Questions for Practice / Viva Answers

### Q1. What is tokenization, and why do language models need it?
**Answer**:  
Tokenization is the process of breaking raw text into smaller discrete units called **tokens** (such as words, subwords, characters, or bytes) and mapping them to numerical integers (Token IDs). Language models cannot process continuous strings directly; their neural network layers operate on numerical matrices and embedding lookups. Tokenization bridges human language and machine computation.

---

### Q2. What is the difference between a word and a subword token?
**Answer**:  
- **Word token**: Splits text strictly on whitespace/punctuation boundaries. If an unseen word appears (e.g., `"unhappiness"`), word-level tokenization assigns it an `[UNK]` (unknown) token, losing semantic information and requiring huge vocabularies.
- **Subword token**: Breaks words into smaller, frequently occurring morphemic chunks (e.g., `["un", "##happi", "##ness"]`). Subword tokenization keeps vocabulary sizes compact (~30k–250k) while allowing any word—even rare or newly coined words—to be reconstructed from known subwords without generating `[UNK]`.

---

### Q3. Explain the basic idea of Byte Pair Encoding (BPE).
**Answer**:  
Byte Pair Encoding (BPE) begins with a base vocabulary containing individual characters or raw bytes. It iteratively finds the most frequent pair of adjacent symbols in the training corpus and merges them into a single new subword unit. This merge process repeats for a fixed number of merge iterations until the desired vocabulary size is achieved. During inference, greedy longest-match merge rules are applied in the exact order they were learned.

---

### Q4. How does WordPiece split an unknown or rare word?
**Answer**:  
WordPiece checks if the whole word exists in its vocabulary. If not, it greedily finds the longest subword matching the start of the word. For the remaining string, it looks for subwords marked with a special continuation prefix (like `##` in BERT) indicating non-initial position. If a character cannot be matched even at the character level, it produces `[UNK]`. For example, `"Artificial"` splits into `["Arti", "##ficial"]`.

---

### Q5. What is SentencePiece? Does SentencePiece always mean the Unigram algorithm?
**Answer**:  
SentencePiece is a language-independent subword tokenization framework that treats input text as a raw stream of characters without relying on language-specific pre-tokenizers or whitespace rules. It replaces whitespace with a visible meta-symbol (e.g., `_` or ` `).  
**No**, SentencePiece does not always mean Unigram. SentencePiece is an engine/framework that supports two main subword algorithms: **BPE** (Byte Pair Encoding, as used by XLM-RoBERTa and LLaMA) and **Unigram** (as used by ALBERT and T5).

---

### Q6. Why might GPT-2 split Telugu or Hindi text into more tokens than a multilingual tokenizer?
**Answer**:  
1. **Training Data Distribution**: GPT-2 was trained predominantly on English WebText (English-centric). Indic scripts (Telugu, Devanagari) were virtually absent from its training corpus.
2. **Byte Fallback**: GPT-2 utilizes byte-level BPE. Because Telugu and Hindi characters and diacritics are multi-byte UTF-8 sequences (typically 3 bytes per character) and GPT-2 has no merged subwords for them in its vocabulary, it is forced to decompose each non-ASCII character into individual byte tokens (`à`, `°`, etc.).
3. **Multilingual Models**: In contrast, Multilingual BERT and XLM-RoBERTa were trained on massive multilingual corpora spanning 100+ languages and explicitly learned Indic subwords in their vocabularies (e.g., `ప్రపంచ`, `दुनिया`), producing far fewer tokens.

---

### Q7. Does a lower token count always mean that a tokenizer is better? Give a reason.
**Answer**:  
**No**. A lower token count indicates higher compression efficiency for that specific text, but:
1. It might require an excessively large vocabulary (e.g., 250,000+ tokens), which increases the embedding matrix size and computational/memory footprint of the model.
2. An over-compressed token representation can lose fine-grained morphological details, whereas balanced subword segmentation retains semantic compositionality.
3. Model evaluation depends on the downstream task accuracy and memory efficiency, not just raw token count.

---

### Q8. What are token IDs, and where are they used?
**Answer**:  
Token IDs are unique integers representing the index of each token in the tokenizer's fixed vocabulary dictionary. They are fed directly into the model's **Embedding Layer** to retrieve corresponding high-dimensional dense vector representations (word embeddings), which are subsequently passed into Transformer attention layers.

---

### Q9. Why should we compare tokenizers using the same input sentences?
**Answer**:  
Comparing tokenizers on identical input sentences ensures a controlled experiment. Differences in token counts, subword segmentation boundaries, and ID mappings can be attributed directly to each tokenizer's vocabulary design, underlying algorithm, and language training distribution rather than variances in sentence length, semantic complexity, or syntactic structure.

---

### Q10. What is the difference between token count and the number of characters in a sentence?
**Answer**:  
- **Character count**: The exact count of individual typographic symbols (letters, spaces, punctuation, diacritics, Unicode code points) in the text string (e.g., `"world."` has 6 characters).
- **Token count**: The number of atomic subword chunks into which the tokenizer divides the text (e.g., `"world."` may be 2 tokens: `"world"` and `"."`).  
In languages with rich vocabularies, token count is usually much smaller than character count for in-domain text (due to subword compression), but can exceed character count when an out-of-domain byte-fallback occurs (as seen with GPT-2 on Telugu where 38 characters produced 112 tokens).
