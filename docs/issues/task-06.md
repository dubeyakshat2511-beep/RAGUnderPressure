# [Task 06] Meaning Beats Words — Semantic Search with Sentence Embeddings

**Beginner–Intermediate · Open for all · 20 points**

Suppose a student asks about the “powerhouse of the cell” or phrases a Biology question in different words from the textbook. A keyword retriever like TF-IDF looks for exact word overlap, so paraphrases and synonyms can miss the right page even when the meaning matches.

Sentence embeddings turn passages and questions into dense vectors so texts with similar meaning land close together. **Your goal** is to build a local sentence-embedding retriever, run both **sentence-embedding search** and a **TF-IDF baseline** on the **exact same passages** across all 60 NCERT Biology questions, score both with the supplied evaluator and compare where meaning beats exact words — and where it does not.

You can start here even if you missed earlier tasks.

## 1. Use one shared passage file

Use Python 3.12.10. Open a terminal in the project folder containing `scripts/`.

Use the passages you already extracted from all 32 NCERT Biology PDFs, or follow steps 2–5 of the [Starter Pack](../../starter/README.md) and extract the page-sized baseline:

```sh
python scripts/extract_pages.py --output generated/task06-passages.jsonl
```

With the supplied PDFs, the basic extractor writes **480 passages**. Your own chunks may give a different count, as long as every passage follows the [retrieval contract](../retrieval-contract.md) and cites one or two adjacent [official Page IDs](../page-ids.md) from the same PDF.

**Keep the comparison fair.** Run **both** your TF-IDF baseline and your sentence-embedding retriever on the **exact same passage file** and the same [60 benchmark questions](../../benchmarks/text/v1/questions.jsonl). Changing chunks between the two methods mixes chunking effects with retrieval-method effects — chunking experiments come in Task 07.

Keep the labels in `qrels.jsonl` and the chapter and difficulty fields in `metadata.jsonl` strictly out of ranking.

## 2. What to build

In your own GitHub repository, build a reproducible comparison of two retrievers over the same passage collection:

1. **Sentence-embedding retriever (dense retrieval).**
   - Use a reproducible, open-source local sentence-embedding model that runs on CPU, such as `all-MiniLM-L6-v2` or `BAAI/bge-small-en-v1.5` via `sentence-transformers` (or another open-source sentence-embedding model you document clearly).
   - Encode every passage once with that model, then encode each question with the **same** model.
   - Score passages by cosine similarity (for example, L2-normalizing vectors and taking dot products). Sort highest score first with a deterministic tie-breaker such as `passage_id`.
   - Return up to **10 distinct passage IDs** per question and save all 60 rows to `generated/task06-dense-results.jsonl`.
   - Return `[]` for an empty or whitespace-only query.
2. **TF-IDF baseline on the same passages.**
   - Reuse your [Task 04](task-04.md) or [Task 05](task-05.md) TF-IDF retriever, or build a clean TF-IDF baseline (for example with `scikit-learn`) over the **exact same** passage file.
   - Return up to **10 distinct passage IDs** per question, using `[]` when no terms match, and save all 60 rows to `generated/task06-tfidf-results.jsonl`.
3. **Keep the experiment clean.**
   - Rank using only the question text and passage text. Copy each `question_id` into the output.
   - **Stay on pure dense vs TF-IDF for this task.** Hybrid fusion (RRF), BM25, multi-chunking sweeps, cross-encoder rerankers, LLM-based ranking or query rewriting and question-to-page lookups are outside Task 06.
   - Keep the benchmark files and scoring scripts unchanged.
   - Keep model weights, saved embeddings, vector indexes (`.faiss`, `.index`, `.npy`, `.pt`), PDFs, extracted passages and generated reports local.

These two rows show the required [ranking format](../retrieval-contract.md) using invented IDs:

```jsonl
{"question_id":"example-1","passage_ids":["passage-7","passage-2"]}
{"question_id":"example-2","passage_ids":[]}
```

## 3. Validate and score both runs

Run all four commands from the project folder. If you used a different passage file, replace `generated/task06-passages.jsonl` with that exact file in **all four** commands.

```sh
python scripts/validate_retrieval.py --passages generated/task06-passages.jsonl --results generated/task06-tfidf-results.jsonl
python scripts/evaluate_retrieval.py --questions benchmarks/text/v1/questions.jsonl --qrels benchmarks/text/v1/qrels.jsonl --passages generated/task06-passages.jsonl --results generated/task06-tfidf-results.jsonl --benchmark-version text-v1 --json-output generated/task06-tfidf-report.json

python scripts/validate_retrieval.py --passages generated/task06-passages.jsonl --results generated/task06-dense-results.jsonl
python scripts/evaluate_retrieval.py --questions benchmarks/text/v1/questions.jsonl --qrels benchmarks/text/v1/qrels.jsonl --passages generated/task06-passages.jsonl --results generated/task06-dense-results.jsonl --benchmark-version text-v1 --json-output generated/task06-dense-report.json
```

Check **both** runs for **60 valid ranked results, 50 answerable questions, 10 excluded and 0 missing results**. Record **Page Recall@1, @3, @5 and @10** side by side for TF-IDF and sentence embeddings.

Open both JSON reports (`generated/task06-tfidf-report.json` and `generated/task06-dense-report.json`) and compare `per_question` against [qrels.jsonl](../../benchmarks/text/v1/qrels.jsonl) and the PDFs:

- **Where sentence embeddings won:** Pick one answerable question where dense retrieval reached a labeled page earlier than TF-IDF (or found a labeled page TF-IDF missed). Explain why meaning helped.
- **Where TF-IDF won or dense retrieval missed:** Pick one answerable question where TF-IDF outperformed dense retrieval, or where dense retrieval missed a labeled page. Check the original PDF page and explain what hurt dense search (for example, exact biological terms, acronyms or long pages truncated by the embedding model’s token limit).
- **Unfamiliar or unsupported query behavior:** Test a made-up term or inspect one of the 10 unsupported benchmark questions with both retrievers. Unlike TF-IDF, dense retrieval still computes cosine scores for unfamiliar text unless you apply a threshold — compare what both methods returned.

**Report honest scores.** Recall numbers are for learning and comparison only and have **no effect on OpenCode points**. If TF-IDF beats your dense model on some or all cutoffs, explain why — that finding is valuable and directly motivates Task 07.

## 4. Submit your work

1. **In your own GitHub repository**, include your sentence-embedding retriever, your TF-IDF baseline, pinned dependencies, tests and a README with the exact commands to reproduce both runs. Include a normal search test and an edge-case test (such as an empty query or an unfamiliar term). Keep PDFs, extracted passages, model weights, embeddings, indexes and generated JSON files out of Git.
2. **In your fork of this project**, copy the [Task 06 report template](../../submissions/task-06/README.md) and submit only `submissions/task-06/<college-roll-number>.md`.
3. Follow the [contribution guide](../../CONTRIBUTING.md) and [PR template](../../.github/PULL_REQUEST_TEMPLATE.md). Use the actual GitHub issue number assigned to Task 06.

The common OpenCode submission cutoff applies. Please respond to review feedback within five days or request an extension.
