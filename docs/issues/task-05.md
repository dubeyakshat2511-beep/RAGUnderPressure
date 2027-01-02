# [Task 05] How Good Is Your Search? — Evaluate NCERT Retrieval

**Beginner–Intermediate · Competitive · 2 days (48 hours) from the Task 05 Discord announcement**

Anyone can submit directly without claiming the issue or waiting for assignment. Open your PR within the 48-hour window. After the deadline, mentors will review all eligible submissions together. Only the top three PRs will be merged and awarded points.

| Place | OpenCode points |
| --- | ---: |
| 1st | 30 |
| 2nd | 20 |
| 3rd | 10 |

Your search tool returns ten passages. Did the first one come from a page that answers the question? Did you find more useful pages by reading further down the list?

**Your goal** is to run a keyword search tool on all 60 NCERT Biology questions, measure how many relevant pages it finds and explain where it succeeds or fails. We provide the questions, labeled pages and scoring script. You provide the search code and analysis.

## 1. Try the evaluator first

Use Python 3.12.10. Open a terminal in the project folder containing `scripts/`. Run this small example with the supplied practice files. You can do this before downloading any PDFs.

```sh
python scripts/evaluate_retrieval.py --questions examples/evaluation/questions.jsonl --qrels examples/evaluation/qrels.jsonl --passages examples/evaluation/passages.jsonl --results examples/evaluation/results.jsonl --benchmark-version synthetic-v1
```

Expect Recall@1 of **0.3750** and Recall@3, @5 and @10 of **0.5000**. The practice files deliberately omit one ranking. Use your own NCERT scores in the report.

### What does Page Recall@K mean?

K is the number of **ranked passages** you look at. The evaluator collects the distinct source Page IDs from those passages and checks what fraction of the labeled pages they cover.

Suppose the labeled pages are A and B. Your first three passages cite A, A and B in that order.

| Cutoff | Pages found | Page Recall |
| --- | --- | ---: |
| First passage | A | 1 out of 2 = 0.50 |
| First three passages | A and B | 2 out of 2 = 1.00 |

The second passage still takes a rank even though it repeats page A. The evaluator averages each cutoff over the **50 answerable questions**. The other **10 unsupported questions** are excluded from the average. See the [evaluation guide](../evaluation-guide.md) for details.

## 2. What to build

In your own GitHub repository, adapt your [Task 04 retriever](task-04.md) or build a keyword search tool such as **TF-IDF or BM25**. It should work on new questions too. You can join without submitting earlier tasks.

1. **Prepare your passages.** Use your own extraction from all 32 NCERT Biology PDFs. If you are starting here, follow steps 2–5 of the [Starter Pack](../../starter/README.md), then run the command below. It writes 480 passages with the supplied PDFs. Your own chunks may give a different count.

   ```sh
   python scripts/extract_pages.py --output generated/task05-passages.jsonl
   ```

2. **Search all 60 questions.** Give your retriever the passage file and [questions.jsonl](../../benchmarks/text/v1/questions.jsonl). Rank using the question text and passage text. Copy each question ID into the output. Keep the labels in `qrels.jsonl` and the chapter and difficulty information in `metadata.jsonl` out of ranking.
3. **Save the results.** Write one row per question to `generated/task05-results.jsonl`. Return up to 10 distinct passage IDs in descending relevance order. Use `[]` when nothing matches. Include all 60 rows, even for questions with no matches.

These two rows illustrate the [ranking format](../retrieval-contract.md) using invented IDs.

```jsonl
{"question_id":"example-1","passage_ids":["passage-7","passage-2"]}
{"question_id":"example-2","passage_ids":[]}
```

Keep each passage linked to the [official Page IDs](../page-ids.md) that supplied its text. A passage can cite one page or two adjacent pages in the same PDF, in order. Use the original IDs when splitting passages.

**For this task, use lexical retrieval only.** Embedding models, LLM-based ranking, hardcoded answers and question-to-page lookups are outside the task. Keep the benchmark files and scoring script unchanged.

## 3. Score your NCERT run

Run both commands from the project folder. If you reused an earlier extraction, replace the passage path in **both** commands with the exact file your retriever searched. Use separate output names to preserve older runs.

```sh
python scripts/validate_retrieval.py --passages generated/task05-passages.jsonl --results generated/task05-results.jsonl
python scripts/evaluate_retrieval.py --questions benchmarks/text/v1/questions.jsonl --qrels benchmarks/text/v1/qrels.jsonl --passages generated/task05-passages.jsonl --results generated/task05-results.jsonl --benchmark-version text-v1 --json-output generated/task05-report.json
```

Check for **60 valid ranked results, 50 answerable questions, 10 excluded and 0 missing results**. An empty list is a submitted result. An omitted row counts as missing and scores zero for an answerable question.

Record **Page Recall@1, @3, @5 and @10**. Open `generated/task05-report.json` and look under `per_question`. Choose two answerable questions with different outcomes if possible. For each one, compare the top passages’ source pages with the labeled pages in [qrels.jsonl](../../benchmarks/text/v1/qrels.jsonl). Explain what helped or hurt the match, then suggest one change you would test next.

## 4. Submit your work

- **Your repository** should contain your search code, dependencies, tests and a README with the exact commands to reproduce the run. Include a normal search and an edge case, such as a query with no matching terms.
- **Your pull request** should add only `submissions/task-05/<college-roll-number>.md`. Copy the [Task 05 report template](../../submissions/task-05/README.md) and follow the [PR template](../../.github/PULL_REQUEST_TEMPLATE.md) and [contribution guide](../../CONTRIBUTING.md). Keep PDFs, extracted text, indexes and generated reports local.

## 5. How mentors choose the winners

Mentors compare implementation correctness, testing, reproducibility, code quality and the quality of your analysis. **Neither submission order nor Recall scores affect placement or break ties.** Explain your results honestly, including low scores and missed pages.

The top three earn the points listed above. Other entries receive no points. Passing the automated checks alone does not guarantee a place. Please respond to review feedback within five days or request an extension. This feedback period does not extend the submission deadline.
