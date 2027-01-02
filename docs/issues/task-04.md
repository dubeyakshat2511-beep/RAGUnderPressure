# [Task 04] Build the Librarian — Search NCERT Biology with TF-IDF

**Beginner · Open for all · 20 points**

Suppose a student asks, “What is the function of mitochondria?” Which three passages would you show them first? Build a Python search tool that finds relevant passages in the NCERT Biology textbooks and shows where each one came from.

**Your final goal** is to enter a new question, get a ranked list of passages and open the original PDF pages to check the results. Generating answers and measuring Recall come later.

## 1. What to do first

Start with the [three practice passages](../../examples/retrieval/passages-valid.jsonl) and [two practice questions](../../examples/retrieval/queries.jsonl). Each line is one JSON record. Read the question about leaf cells and pick the passage you would rank first. Once your code works, see whether it agrees.

For example, the first practice question looks like this.

```json
{"question_id":"dev-001","question":"Which synthetic passage mentions leaf cells?"}
```

With K = 1, you would expect `sample-001` to come first because it mentions both “leaf” and “cells”.

For the full run, use the passages you extracted from all 32 NCERT PDFs in [Task 03](task-03.md). If you are joining now, follow steps 2–5 of the [Starter Pack](../../starter/README.md) to set up Python 3.12.10 and download the PDFs. Then run this command from the project folder containing `scripts/`.

```sh
python scripts/extract_pages.py --output generated/task04-passages.jsonl
```

The basic extractor produces 480 passages. Your own splitting strategy may produce a different count. Use the same passage file for search and validation. If you already have Task 03 output, replace `generated/task04-passages.jsonl` below with its path.

## 2. What to build

We provide the extractor, practice data and validator. **You write the search tool** in your own GitHub repository. It should accept a passage file, questions and a value for **K**, the maximum number of results per question. Try K = 3 first.

1. **Build a TF-IDF index.** TF-IDF stands for *term frequency–inverse document frequency*. It gives more weight to words that occur often in a passage but rarely across the collection. A word like “mitochondria” can be more useful for search than “the”. Treat each passage as one document and learn the vocabulary and weights from the passage text once.
2. **Score each question.** Convert the question text using the same vocabulary and weights. Compare it with each passage using cosine similarity, a measure of how closely their weighted words match. You may use a library such as scikit-learn or implement TF-IDF yourself.
3. **Return the Top K passages.** Sort by score, highest first. Keep distinct passage IDs. Two passages from the same page can both rank. Use a consistent rule for ties, such as sorting equal scores by passage ID. Return fewer than K if needed and an empty list if nothing matches.
4. **Show the source.** For each hit, display its rank, passage ID, similarity score, document ID and official `source_page_ids`. Show a short text preview locally so you can judge the match. Keep each passage linked to its original one or two adjacent pages in the same PDF.

Rank using the question and passage text. Use question IDs only to label results. Keep answer keys, known page locations and hardcoded rankings out of your search code.

## 3. How to check your results

**Save the ranking.** Write one JSON line per question. Store the ordered passage IDs here and show the scores and sources in your terminal. Here is a [ranking file](../retrieval-contract.md) for the two practice questions with K = 1.

```jsonl
{"question_id":"dev-001","passage_ids":["sample-001"]}
{"question_id":"dev-002","passage_ids":["sample-002"]}
```

**Switch to NCERT.** Rebuild your index with your extracted passages. Write two Biology questions in the same input format using different question IDs, or choose two from [questions.jsonl](../../benchmarks/text/v1/questions.jsonl). Save your actual NCERT rankings in `generated/task04-results.jsonl`. Use the IDs from your own run.

**Validate the NCERT run.** From the project folder, run the following command with your actual file paths.

```sh
python scripts/validate_retrieval.py --passages generated/task04-passages.jsonl --results generated/task04-results.jsonl
```

Check that the number of valid ranked results matches the number of questions you ran. The validator checks file structure and IDs. You still need to check score order, source accuracy and relevance.

**Try two different Biology questions.** Record the ranked results for both. Open the top result’s [source page](../page-ids.md) for each question. Explain what makes the passage useful or why it missed the point. Try rephrasing one question and see whether the top result changes.

**Test an unfamiliar term.** Try a made-up word absent from your index. If all scores are zero, return `[]`. A list of arbitrary passages would mislead the reader.

## 4. How to submit

1. In your own repository, include the Python code, dependencies and a README with the exact commands to reproduce your results. Keep PDFs, extracted text, indexes and generated files local.
2. In your fork of this project, copy the [Task 04 report template](../../submissions/task-04/README.md). Submit only `submissions/task-04/<college-roll-number>.md`.
3. Follow the [contribution guide](../../CONTRIBUTING.md) and [PR template](../../.github/PULL_REQUEST_TEMPLATE.md). Use the actual GitHub issue number for Task 04.

The common OpenCode submission cutoff applies. Please respond to review feedback within five days or request an extension.
