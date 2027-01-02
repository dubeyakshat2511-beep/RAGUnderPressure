# Task 04 submission guide

Read [Build the Librarian](../../docs/issues/task-04.md) first. Put your TF-IDF search code in your own GitHub repository. Your pull request here contains **one Markdown report**.

## What to record

Run your search tool on the passages you extracted from all 32 PDFs. Choose two Biology questions and save the ranked hits for each. Check the top hits against the original PDF pages. Include the score and IDs so a reviewer can find the same passages. Describe the results in your own words and keep textbook text and screenshots out of the report.

The example table has space for three hits per question. Adjust the rows to match your K and actual results. If a question has no matches, record `[]` and explain why. A weak match is worth discussing. There is no minimum score to reach.

## Copy this report

On a branch of your fork, create `submissions/task-04/<college-roll-number>.md`, for example `submissions/task-04/IIT2025123.md`. Copy the block below into your new file, replace the bracketed prompts and leave this README unchanged.

```markdown
# Task 04 — Build the Librarian

- **Name:** [your name]
- **College Name:** [your college]
- **College Roll Number:** [your roll number]
- **Task Number:** Task 04
- **GitHub Issue:** #[actual GitHub issue number]
- **Implementation Repository:** [HTTPS URL of your GitHub repository]

## How my search works

[How did you prepare the passages and questions? Explain TF-IDF, how you scored matches and how you handled ties in your own words.]

## How to reproduce my results

- Python version and setup: [version and dependency installation command]
- Passage source: [extractor, settings, input locations and extraction command]
- Questions: [input file or instructions to recreate the queries below]
- Search: [working folder, command, K and settings]
- Validation: [exact command, valid passage count and ranked result count]

## Two NCERT searches

- Q1: [first question and its question ID]
- Q2: [second question and its question ID]

| Question | Rank | Passage ID | Score | Document ID | Official source Page ID(s) |
| --- | ---: | --- | ---: | --- | --- |
| Q1 | 1 | [ID] | [score] | [document] | [full Page ID or IDs] |
| Q1 | 2 | [ID] | [score] | [document] | [full Page ID or IDs] |
| Q1 | 3 | [ID] | [score] | [document] | [full Page ID or IDs] |
| Q2 | 1 | [ID] | [score] | [document] | [full Page ID or IDs] |
| Q2 | 2 | [ID] | [score] | [document] | [full Page ID or IDs] |
| Q2 | 3 | [ID] | [score] | [document] | [full Page ID or IDs] |

## What I checked

- Q1: [What did you find on the top result’s PDF page? Did it help?]
- Q2: [What did you find on the top result’s PDF page? Did it help?]
- Rephrased question: [new wording and what happened to the top match]
- No-match test: [unfamiliar term and actual output]

## What I learned

[Explain one strength or limitation of TF-IDF that you observed in your searches.]

## AI assistance disclosure

[Name the tools you used, how they helped and what you checked yourself, or write None.]
```

## Open the pull request

- Use a title like `[Task 04] Submission - IIT2025123` with your own roll number.
- Start the [PR description](../../.github/PULL_REQUEST_TEMPLATE.md) with `Issue : #<actual-issue-number>`. Copy the number from the published issue URL into both the PR and report. Keep `Task 04` as the task number.
- Fill in **Learnings** and **AI Assistance Disclosure**. Write `None` if you used no AI tools.
- Check **Files changed** for just your report and follow the [contribution guide](../../CONTRIBUTING.md).
