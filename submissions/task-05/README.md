# Task 05 submission guide

Start with [How Good Is Your Search?](../../docs/issues/task-05.md). Put your retriever, tests and setup instructions in your own GitHub repository. Submit **one Markdown report** here.

**Competitive · 2 days (48 hours) from the Task 05 Discord announcement.** Open your PR directly within this window. No claim or assignment is required. Mentors review all eligible submissions together after the deadline.

Only the top three PRs will be merged. **1st earns 30 points, 2nd earns 20 points and 3rd earns 10 points.** Other entries receive no points.

## Read your evaluation report

After scoring your NCERT rankings, open `generated/task05-report.json`. Use the report labeled `text-v1`. The practice run is labeled `synthetic-v1`.

| Where to look | What to record |
| --- | --- |
| `overall_page_recall` | Copy the four values for 1, 3, 5 and 10. Use decimals between 0 and 1. |
| `answerable_questions`, `unanswerable_questions_excluded`, `missing_retrieval_results` | For a complete run, expect 50, 10 and 0 respectively. |
| `per_question` | Pick two entries where `answerable` is true. Look for an early match and a late or missed match if available. |

To investigate one question, find its `question_id` in your rankings. Look up the returned passage IDs in your passage file and read their `source_page_ids`. After ranking, compare them with the question’s `relevant_page_ids` in [qrels.jsonl](../../benchmarks/text/v1/qrels.jsonl). Describe the evidence in your own words. An unsupported question has `null` scores and is outside the average.

## Copy this report

On a branch of your fork, create `submissions/task-05/<college-roll-number>.md`, for example `submissions/task-05/IIT2025123.md`. Copy the block below into the new file. Replace all bracketed prompts and leave this README unchanged.

```markdown
# Task 05 — How Good Is Your Search?

- **Name:** [your name]
- **College Name:** [your college]
- **College Roll Number:** [your roll number]
- **Task Number:** Task 05
- **GitHub Issue:** #[actual GitHub issue number]
- **Implementation Repository:** [HTTPS URL of your GitHub repository]

## My search method

[Explain your lexical method, how you prepared the passages, how you ranked matches and what happens when no terms match. State which inputs the search code reads.]

## How to reproduce my run

- Python and dependencies: [versions and installation command]
- Corpus and benchmark: ncert-bio-v1 and text-v1
- Input locations and extraction: [paths, command, settings and passage count]
- Retrieval: [working folder, exact command and settings for all 60 questions]
- Validation and scoring: [exact commands, paths and number of valid rankings]
- Tests: [command, normal case, edge case and actual results]

## My NCERT results

| Answerable | Excluded | Missing results |
| ---: | ---: | ---: |
| [count] | [count] | [count] |

| Page Recall@1 | Page Recall@3 | Page Recall@5 | Page Recall@10 |
| ---: | ---: | ---: | ---: |
| [score] | [score] | [score] | [score] |

## Two questions I investigated

| Question ID | Labeled Page IDs | Matching pages and first rank found, or missed | Recall@1 | Recall@10 |
| --- | --- | --- | ---: | ---: |
| [ID] | [IDs] | [what I found] | [score] | [score] |
| [ID] | [IDs] | [what I found] | [score] | [score] |

- First question: [Explain why your search found or missed the evidence.]
- Second question: [Explain what happened and what you checked in the source.]

## What I learned

[What changed as K increased? What limitation did you observe? Suggest one improvement and explain how you would test it.]

## AI assistance disclosure

[Name any tools used, how they helped and what you verified yourself, or write None.]
```

## Open the pull request

- Use a title like `[Task 05] Submission - IIT2025123` with your own roll number.
- Start the [PR description](../../.github/PULL_REQUEST_TEMPLATE.md) with `Issue : #<actual-issue-number>`. Copy the number from the published issue URL into both the PR and report. Keep `Task 05` as the task number.
- Fill in **Learnings** and **AI Assistance Disclosure**. Write `None` if you used no AI tools.
- Check **Files changed** for exactly one report. Leave PDFs, textbook excerpts, screenshots, indexes, rankings and generated JSON out of the PR. Follow the [contribution guide](../../CONTRIBUTING.md).

Report the scores you observed. Reviewers assess correctness, tests, reproducibility, code quality and analysis. Submission order and Recall scores have no effect on placement or points.
