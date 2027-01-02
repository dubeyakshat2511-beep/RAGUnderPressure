# Task 06 submission guide

Start with [Meaning Beats Words](../../docs/issues/task-06.md). Put your sentence-embedding retriever, TF-IDF baseline, tests and reproduction instructions in your own GitHub repository. Submit **one Markdown report** here.

**Beginner–Intermediate · Open for all · 20 points.** Run both retrievers on the **exact same passage file** and all 60 NCERT Biology questions, then evaluate both runs with the supplied evaluator.

## Read your evaluation reports

After scoring both runs, open `generated/task06-tfidf-report.json` and `generated/task06-dense-report.json`. Use the reports labeled `text-v1`.

| Where to look | What to record |
| --- | --- |
| `overall_page_recall` | Copy the four values for 1, 3, 5 and 10 from **both** reports. Use decimals between 0 and 1. |
| `answerable_questions`, `unanswerable_questions_excluded`, `missing_retrieval_results` | For each complete run, expect 50, 10 and 0 respectively. |
| `per_question` | Compare the two reports to find one answerable question where sentence embeddings improved over TF-IDF and one where TF-IDF won or dense retrieval missed. |

To compare one question, look up its `question_id` in both ranking files (`task06-tfidf-results.jsonl` and `task06-dense-results.jsonl`), map the top passage IDs back to their `source_page_ids` in your shared passage file and compare them with `relevant_page_ids` in [qrels.jsonl](../../benchmarks/text/v1/qrels.jsonl). Describe the evidence in your own words and keep raw textbook excerpts and screenshots out of the report.

## Copy this report

On a branch of your fork, create `submissions/task-06/<college-roll-number>.md`, for example `submissions/task-06/IIT2025123.md`. Copy the block below into the new file. Replace all bracketed prompts and leave this README unchanged.

```markdown
# Task 06 — Meaning Beats Words

- **Name:** [your name]
- **College Name:** [your college]
- **College Roll Number:** [your roll number]
- **Task Number:** Task 06
- **GitHub Issue:** #[actual GitHub issue number]
- **Implementation Repository:** [HTTPS URL of your GitHub repository]

## My dense and TF-IDF setup

- **Shared passage collection:** [extractor/chunking used, passage count and max pages per passage]
- **Embedding model:** [exact model name, library, vector dimension and max sequence length]
- **Dense ranking method:** [how passages and questions are encoded, similarity metric, normalization and tie-breaking]
- **TF-IDF baseline:** [library/settings used on the same passage file and how zero-score queries return `[]`]
- **Empty and unfamiliar query handling:** [what each retriever returns for a blank query and for unfamiliar terms]

## How to reproduce both runs

- Python and dependencies: [Python version and exact install command]
- Corpus and benchmark: ncert-bio-v1 and text-v1
- Shared passage preparation: [input path, exact command and passage count]
- TF-IDF retrieval: [working folder, exact command and output path]
- Dense retrieval: [working folder, exact command and output path]
- Validation and scoring: [exact commands for both runs and valid ranking counts]
- Tests: [command, normal search case, edge case and actual results]

## Side-by-side NCERT results

| Run | Answerable | Excluded | Missing results |
| --- | ---: | ---: | ---: |
| TF-IDF baseline | [count] | [count] | [count] |
| Sentence embeddings | [count] | [count] | [count] |

| Metric | TF-IDF baseline | Sentence embeddings | Difference (Dense − TF-IDF) |
| --- | ---: | ---: | ---: |
| Page Recall@1 | [score] | [score] | [delta] |
| Page Recall@3 | [score] | [score] | [delta] |
| Page Recall@5 | [score] | [score] | [delta] |
| Page Recall@10 | [score] | [score] | [delta] |

## Question-by-question comparison

| Case | Question ID | Labeled Page IDs | TF-IDF first matching rank & Recall@10 | Dense first matching rank & Recall@10 |
| --- | --- | --- | --- | --- |
| Dense beat TF-IDF | [ID] | [IDs] | [rank / missed, score] | [rank / missed, score] |
| TF-IDF won or dense missed | [ID] | [IDs] | [rank / missed, score] | [rank / missed, score] |

- **Where sentence embeddings won:** [Explain what wording or concept dense retrieval matched that TF-IDF missed or ranked lower.]
- **Where TF-IDF won or dense retrieval missed:** [Explain what you saw on the PDF page — e.g., exact terminology, acronyms, distractor similarity or token-length truncation.]
- **Unfamiliar or unsupported query check:** [Name the made-up term or unsupported benchmark `question_id` you tested and compare TF-IDF vs dense output and scores.]

## What I learned

[Summarize when semantic search beat keyword search on NCERT Biology, one limitation of dense retrieval on your current passages and one experiment you would test next.]

## AI assistance disclosure

[Name any tools used, how they helped and what you verified yourself, or write None.]
```

## Open the pull request

- Use a title like `[Task 06] Submission - IIT2025123` with your own roll number.
- Start the [PR description](../../.github/PULL_REQUEST_TEMPLATE.md) with `Issue : #<actual-issue-number>`. Copy the number from the published issue URL into both the PR and report. Keep `Task 06` as the task number.
- Fill in **Learnings** and **AI Assistance Disclosure**. Write `None` if you used no AI tools.
- Check **Files changed** for exactly one report. Leave PDFs, textbook excerpts, screenshots, model weights, embeddings, vector indexes, rankings and generated JSON out of the PR. Follow the [contribution guide](../../CONTRIBUTING.md).

Report the exact scores you observed. Page Recall is for learning and comparison only and has no effect on OpenCode points.
