# Week 1 Report — Task 0: Your First LLM Call

## 1. Provider and Model

- **Provider:** Groq (OpenAI-compatible API)
- **Model:** `openai/gpt-oss-120b`
- **Base URL:** `https://api.groq.com/openai/v1`

## 2. Level 1 — Make the LLM Call Work

Implemented the `chat()` function in `tutor/llm.py`.

The function:
- Gets the API client using `get_client()`.
- Sends messages to the configured LLM.
- Accepts model, temperature and max-token parameters.
- Returns the generated response.

**Verification:**
- `pytest tests/week1 -k task0` — 2 tests passed.
- `python setup/verify_setup.py --llm` — successful.
- `python scripts/ask.py "What is a heap?" --no-rag` — successful.

## 3. Level 2 — Hunt for Hallucinations

Tested the model using six DSA questions covering easy, tricky and niche concepts.

### Strongest hallucination observed

**Question:** Is `abcab` a Lyndon word?

**Model's answer:** The model identified `abcab` as a Lyndon word.

**Correct answer:** `abcab` is not a Lyndon word because one of its rotations, `ababc`, is lexicographically smaller than `abcab`.

**Why the model got it wrong:** A Lyndon word must be strictly lexicographically smaller than all its non-trivial rotations. The model gave an incorrect example despite explaining the definition correctly.

### System prompt experiment

I asked the same question about the two-pointer technique using two different system prompts:

1. Beginner-tutor prompt: The response was concise, beginner-friendly and included a small example.
2. Pirate prompt: The response adopted pirate-style language and a different presentation while retaining the technical explanation.

**Observation:** The system prompt significantly influenced the model's tone, structure and level of detail.

## 4. Level 3 — Robust and Measurable

### A. Retry handling

Implemented retry handling for:
- API connection errors.
- API timeouts.
- Rate-limit errors.

Used exponential backoff with delays of 5 seconds, 10 seconds and so on, depending on the number of attempts.

### B. Logging and performance measurement

Implemented a module-level `LOG` list to record:
- Model name.
- API response latency.
- Prompt token count.
- Completion token count.

Implemented `summary()` to calculate the total number of calls, average latency and total token usage.

### C. Temperature experiment

Asked the same hash-table collision question three times at temperature 0 and three times at temperature 1.0.

| Metric | Result |
|---|---:|
| Total API calls | 6 |
| Average latency | 2.61 seconds |
| Total prompt tokens | 582 |
| Total completion tokens | 4,800 |
| Total tokens | 5,382 |

**Observation:**

At temperature 0, responses were relatively consistent in structure and explanation.

At temperature 1.0, responses showed greater variation in wording, structure and implementation details.

Temperature 0 is preferable for controlled experiments because it reduces sampling variation, making comparisons more consistent.

## 5. Conclusion

Completed Task 0 by integrating an LLM API, testing its responses for hallucinations, experimenting with system prompts and implementing retry handling, logging and performance measurement.

The task provided practical experience with API integration, prompt engineering, model reliability and basic LLM evaluation.

---

# Week 1 Report — Task 1: Build the Corpus

## 6. Corpus Construction

Built a corpus from CP-Algorithms articles using three chunking approaches.

**Dataset:**
- Total articles: 164
- Source: CP-Algorithms
- Output files:
  - `data/corpus_fixed.jsonl`
  - `data/corpus.jsonl`

### A. Fixed-size chunking

Implemented fixed-size chunking with a maximum chunk size of 1,000 characters.

**Results:**
- Articles: 164
- Chunks: 1,858
- Minimum chunk size: 108 characters
- Median chunk size: 1,000 characters
- Maximum chunk size: 1,000 characters

### B. Heading-based chunking

Implemented heading-aware chunking using Markdown headings (`##` and `###`).

The implementation:
- Preserves section hierarchy.
- Ignores headings inside code blocks.
- Removes noise sections such as Practice Problems.
- Drops empty sections.

**Results:**
- Articles: 164
- Chunks: 1,048
- Minimum chunk size: 31 characters
- Median chunk size: 966 characters
- Maximum chunk size: 15,775 characters

### C. Size-aware chunking

Implemented additional logic to:
- Merge sections smaller than 300 characters.
- Split large sections at paragraph boundaries.
- Preserve code blocks without breaking them.

**Results:**
- Articles: 164
- Chunks: 1,124
- Minimum chunk size: 62 characters
- Median chunk size: 1,193 characters
- Maximum chunk size: 7,061 characters

### D. Comparison

| Metric | Fixed-size | Heading-based | Size-aware |
|---|---:|---:|---:|
| Articles | 164 | 164 | 164 |
| Chunks | 1,858 | 1,048 | 1,124 |
| Minimum size | 108 | 31 | 62 |
| Median size | 1,000 | 966 | 1,193 |
| Maximum size | 1,000 | 15,775 | 7,061 |

Size-aware chunking reduced the number of very small and oversized chunks compared with heading-based chunking.

### E. Examples of poorly cut fixed-size chunks

**Example 1: Submask Enumeration**

The first chunk ended with:

"By subtracting from the mask s one unit, we will remove"

The next chunk began with:

"d we want to move on to the next bitmask."

The sentence was split in the middle of a word, breaking the explanation of the submask enumeration algorithm.

**Impact on retrieval:** Retrieving either chunk independently can provide incomplete information about the algorithm.

**Example 2: Arbitrary-Precision Arithmetic**

One chunk ended with:

"If the input can contain leading zeros,"

The next chunk began with a fragment of C++ code.

The explanation and the associated code were separated across chunks.

**Impact on retrieval:** A retrieval system may return incomplete context for questions about handling leading zeros.

### F. Design decision

A key design decision was to preserve complete code blocks and split large sections only at paragraph boundaries.

This avoids breaking code snippets and maintains the logical relationship between explanations and their implementations.

Small sections are merged to reduce fragmented chunks, while large sections are divided into smaller, more manageable pieces.

### G. Verification

- `pytest tests/week1 -k task1` — 13 tests passed.
- Successfully generated fixed-size, heading-based and size-aware corpora.

## 7. Conclusion

Completed Task 1 by implementing multiple chunking strategies and constructing a structured corpus from 164 CP-Algorithms articles.

The comparison demonstrated the limitations of fixed-size chunking and the benefits of heading-aware, size-aware chunking for preserving semantic context and improving the quality of retrieval.




---

# Week 1 Report — Task 2: Keyword Search with BM25

# Week 1 Report — Task 3: Meaning Search with Embeddings (Dense Retrieval) -

## 1. Objective

The objective of Task 2 was to implement a keyword-based retrieval system from scratch using BM25 (Best Matching 25).

The implementation involved tokenization, document statistics, term frequency, inverse document frequency, document length normalization, and relevance-based ranking.

## 2. Implementation Details

### 2.1 Tokenization
Implemented `tokenize()` to:
- Convert text into lowercase tokens.
- Extract alphanumeric sequences using regular expressions.
- Remove common stopwords.

### 2.2 Overlap Scoring
Implemented `overlap_score()` using Python sets to calculate the number of distinct query tokens present in a document.

### 2.3 BM25 Document Statistics
Implemented `BM25.fit()` to precompute:
- Total number of documents (N).
- Individual document lengths and average document length.
- Term frequencies (TF) using `Counter`.
- Document frequencies (DF) using unique tokens per document.
- Inverse document frequencies (IDF).

### 2.4 BM25 Scoring
Implemented the standard BM25 scoring formula using:
- IDF for word importance.
- TF saturation controlled by `k1`.
- Document length normalization controlled by `b`.

### 2.5 Document Ranking
Implemented `top_k()` to:
- Rank documents by BM25 score in descending order.
- Return the top K documents with their scores.
- Resolve ties using lower document indices first.

## 3. Testing and Validation

The implementation was tested using the provided Week 1 Task 2 test suite.

**Test command:**
```bash
pytest tests/week1 -k task2

**Final test results:**

- Tests passed: 11
- Tests failed: 0
- Tests deselected: 29

All 11 Task 2 tests passed successfully, validating tokenization, overlap scoring, IDF calculation, BM25 scoring, parameter handling, and document ranking.

## 4. Key Learnings

- Understood the difference between Term Frequency (TF) and Document Frequency (DF).
- Learned how IDF assigns greater importance to rarer terms.
- Implemented BM25 scoring from scratch.
- Understood the role of `k1` and `b` in BM25 ranking.
- Learned how document length normalization improves relevance scoring.
- Practiced using Python `Counter`, sets, NumPy arrays, and sorting for information retrieval.






# Week 1 Report — Task 3: Meaning Search with Embeddings (Dense Retrieval)

## 1. Objective

The objective of Task 3 was to implement semantic search using text embeddings. Unlike keyword-based search (BM25), dense retrieval finds relevant documents based on their meaning and semantic similarity.

## 2. Implementation Details

### Level 1 — Cosine Similarity and Normalization

Implemented two functions in `tutor/retrieval/dense.py`:

- **`cosine_similarity(a, b)`**: Calculates cosine similarity between two vectors using their dot product and magnitudes. Handles zero vectors by returning `0.0`.
- **`normalize_rows(matrix)`**: Normalizes each row of a matrix to unit length. Handles zero vectors safely.

### Level 2 — Dense Retriever

Implemented the `DenseRetriever` class.

**Build Method (`build()`)**
- Extracts `index_text()` from every chunk.
- Uses the encoder to convert texts into embedding vectors.
- Normalizes the embedding matrix using `normalize_rows()`.

**Search Method (`search()`)**
- Encodes the input query into an embedding.
- Applies the configured query prefix.
- Normalizes the query embedding.
- Computes similarity scores using matrix multiplication.
- Sorts the results by descending similarity.
- Returns the top-k chunks with their similarity scores.

### Level 3 — Caching and Reciprocal Rank Fusion

**Embedding Caching**
- Generates a unique cache path using the encoder model name and chunk content.
- Loads previously saved embeddings when a valid cache file exists.
- Saves newly generated normalized embeddings using NumPy.
- Creates the cache directory automatically when required.

**Reciprocal Rank Fusion (RRF)**

Implemented `reciprocal_rank_fusion()` to combine multiple ranked lists.

The scoring formula is:

\[
RRF(d) = \sum_{r \in R} \frac{1}{k + rank_r(d)}
\]

Where:
- \(d\) = document or chunk.
- \(R\) = collection of ranked lists.
- \(k\) = ranking constant (default 60).
- \(rank_r(d)\) = position of the document in a ranked list.

The function combines scores across rankings and resolves ties based on the order in which chunk IDs first appeared.

## 3. Testing and Results

**Test Command:**

```bash
pytest tests/week1 -k task3
```

**Final Test Result:**

```text
7 passed, 33 deselected in 3.01s
```

All 7 Task 3 tests passed successfully.

## 4. Key Learnings

- Understood how text embeddings represent semantic meaning numerically.
- Learned cosine similarity and vector normalization.
- Implemented semantic search using dense retrieval.
- Understood how caching avoids repeated embedding computations.
- Learned how Reciprocal Rank Fusion combines rankings from multiple retrieval systems.
- Understood the difference between keyword-based retrieval (BM25) and meaning-based retrieval (Dense Retrieval).

## 5. Files Modified

- `tutor/retrieval/dense.py`
- `reports/week1.md`

**Status: COMPLETED**




# Week 1 Report — Task 4: Benchmark and Evaluation

## 1. Objective

The objective of Task 4 was to implement evaluation metrics to measure the performance of information retrieval systems.

These metrics help determine whether the retriever finds relevant documents and how highly those documents appear in the search results.

## 2. Implementation Details

### Level 1 — Hit@K

Implemented `hit_at_k(retrieved_docs, gold_docs, k)`.

- Checks whether at least one relevant document appears in the top K retrieved results.
- Returns `True` if a correct document is found, otherwise `False`.
- Uses Python's `any()` function.

### Level 2 — Recall@K

Implemented `recall_at_k(retrieved_docs, gold_docs, k)`.

- Measures the fraction of relevant documents retrieved within the top K results.
- Uses set intersection to identify matching documents.
- Returns `0.0` when the gold document list is empty.

Formula:

\[
Recall@K = \frac{\text{Relevant documents retrieved in top K}}{\text{Total relevant documents}}
\]

### Level 3 — Reciprocal Rank

Implemented `reciprocal_rank(retrieved_docs, gold_docs)`.

- Finds the position of the first relevant document in the retrieved results.
- Returns the reciprocal of its rank.
- Returns `0.0` if no relevant document is found.

Formula:

\[
RR = \frac{1}{\text{Rank of first relevant document}}
\]

### Mean Reciprocal Rank (MRR)

MRR is calculated by averaging reciprocal rank across all evaluation questions.

\[
MRR = \frac{1}{N}\sum_{i=1}^{N} RR_i
\]

### Full Evaluation

The provided `evaluate_retriever()` function uses these metrics to:
- Evaluate retrieval performance across multiple questions.
- Calculate Recall@1, Recall@3, Recall@5 and Recall@10.
- Calculate MRR.
- Generate per-question results and an overall summary.

## 3. Testing and Results

**Test Command:**

```bash
pytest tests/week1 -k task4
```

**Final Test Result:**

```text
3 passed, 37 deselected in 3.39s
```

All 3 Task 4 tests passed successfully.

## 4. Key Learnings

- Understood how to evaluate information retrieval systems.
- Learned the difference between Hit@K and Recall@K.
- Understood Reciprocal Rank and Mean Reciprocal Rank.
- Learned how evaluation metrics measure both retrieval accuracy and ranking quality.
- Understood how to generate per-question evaluation results and aggregate performance summaries.

## 5. Files Modified

- `tutor/eval/retrieval_metrics.py`
- `reports/week1.md`

**Status: COMPLETED**

# Week 1 Report — Task 5: RAG with Citations

## 1. Objective

The objective of Task 5 was to implement a Retrieval-Augmented Generation (RAG) pipeline that generates answers using retrieved documents and provides source citations.

The system retrieves relevant chunks from the corpus, passes them to the LLM as numbered sources, and generates answers grounded in the retrieved information.

## 2. Implementation Details

### Level 1 — Citation Extraction

Implemented `extract_citations(answer)`.

- Uses regular expressions to identify citations such as `[S1]`, `[S2]` and `[s3]`.
- Extracts source numbers as integers.
- Preserves the order of first appearance.
- Removes duplicate citations.

### Level 2 — Source Formatting and Prompt Construction

**Source Formatting (`format_sources`)**

- Converts retrieved chunks into numbered sources.
- Includes document path, title, section and chunk text.
- Separates sources using blank lines.

**Message Construction (`build_messages`)**

- Creates system and user messages.
- The system prompt instructs the LLM to answer using only the provided sources.
- Includes the numbered sources and student's question in the user message.

**Citation Validation (`check_citations`)**

- Extracts citations from the generated answer.
- Identifies invalid source numbers.
- Checks whether the answer contains citations.
- Detects the predefined refusal response using case-insensitive matching.

### Level 3 — Refusal Behaviour

The system prompt includes instructions for handling questions that cannot be answered using the retrieved sources.

The expected refusal response is:

`I couldn't find this in my notes.`

The prompt also instructs the model not to invent source numbers or use information outside the provided sources.

Note: Refusal behaviour is specified in the prompt but was not independently verified through a live LLM test.

### Full RAG Pipeline

Implemented through the provided `answer_with_rag()` function.

The pipeline:
1. Retrieves relevant chunks using the retriever.
2. Formats the chunks as numbered sources.
3. Sends the question and sources to the LLM.
4. Generates an answer with citations.
5. Validates the citations.
6. Returns the answer, source details and citation-check results.

## 3. Testing and Results

**Task 5 Test Command:**

```bash
pytest tests/week1 -k task5
```

**Task 5 Result:**

```text
4 passed, 36 deselected in 4.33s
```

**Complete Week 1 Test Command:**

```bash
pytest tests/week1
```

**Final Overall Result:**

```text
40 passed in 4.43s
```

All 40 Week 1 tests passed successfully.

## 4. Key Learnings

- Understood Retrieval-Augmented Generation (RAG).
- Learned how to provide retrieved context to an LLM.
- Implemented numbered source formatting and citation extraction.
- Learned how to validate citations and identify invalid references.
- Understood how prompt instructions can enforce source-grounded answers.
- Connected retrieval, LLM generation and citation checking into one pipeline.

## 5. Files Modified

- `tutor/rag.py`
- `reports/week1.md`

**Status: COMPLETED**

---

# Week 1 — Overall Project Summary

## Objective

Build the foundational components of an AI-powered DSA Tutor using an LLM, document retrieval, evaluation metrics and Retrieval-Augmented Generation.

## Completed Tasks

| Task | Description | Status |
|---|---|---|
| Task 0 | Your First LLM Call | Completed |
| Task 1 | Build the Corpus | Completed |
| Task 2 | Keyword Search with BM25 | Completed |
| Task 3 | Meaning Search with Embeddings | Completed |
| Task 4 | Benchmark and Evaluation | Completed |
| Task 5 | RAG with Citations | Completed |

## Technologies and Tools Used

- Python 3.12
- Groq API
- OpenAI-compatible API interface
- `openai/gpt-oss-120b`
- NumPy
- Sentence Transformers
- BM25
- Embeddings and cosine similarity
- Reciprocal Rank Fusion (RRF)
- Pytest
- VS Code
- Git

## Final Testing Summary

**Command:**

```bash
pytest tests/week1
```

**Result:**

```text
40 passed in 4.43s
```

## Overall Learning Outcomes

By completing Week 1, I implemented the foundational components of an AI-powered DSA Tutor, including:

1. LLM integration and API communication.
2. Document collection, preprocessing and chunking.
3. Keyword-based and semantic information retrieval.
4. Hybrid retrieval using Reciprocal Rank Fusion.
5. Retrieval performance evaluation.
6. Retrieval-Augmented Generation with source citations.

**WEEK 1: SUCCESSFULLY COMPLETED — ALL 40 TESTS PASSED.**