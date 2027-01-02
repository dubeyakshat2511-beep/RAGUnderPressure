# Task 03 submission guide

Follow [From PDFs to Knowledge](../../docs/issues/task-03.md) first. Your code goes in your own GitHub repository. Your pull request here contains one Markdown report.

## What to record

Run the supplied basic extractor unchanged on all 32 PDFs. Save its passages as your **baseline**. Read them alongside the PDFs and identify **at least three different problems**. Implement a solution for each, run your improved version on the same collection and validate both outputs. Record the actual counts.

Use one row per problem in the table below. Cover at least two passages overall. A single passage can show multiple problems. Describe what you verified in your own words, for example, “The repeated footer disappeared and the final sentence stayed intact.” Leave textbook text and screenshots out of the report.

## Copy this report

Create `submissions/task-03/<college-roll-number>.md` on a branch of your fork. For example, use `submissions/task-03/IIT2025123.md` for roll number `IIT2025123`. Copy the block below into that file and replace the bracketed prompts. Leave this README unchanged.

```markdown
# Task 03 — From PDFs to Knowledge

- **Name:** [your name]
- **College Name:** [your college]
- **College Roll Number:** [your roll number]
- **Task Number:** Task 03
- **GitHub Issue:** #[actual GitHub issue number]
- **Implementation Repository:** [HTTPS URL of your GitHub repository]

## Problems I found and how I fixed them

| Baseline problem and why it matters | Baseline passage ID | Official source Page ID(s) | My Python fix | Improved passage ID(s) and result checked against the PDF |
| --- | --- | --- | --- | --- |
| [problem 1] | [ID] | [full ID or IDs] | [how it works] | [IDs and what changed] |
| [problem 2] | [ID] | [full ID or IDs] | [how it works] | [IDs and what changed] |
| [problem 3] | [ID] | [full ID or IDs] | [how it works] | [IDs and what changed] |

## How to reproduce my results

- Python version and dependencies: [versions and install command]
- Input locations: [where the project, PDFs and your code should be placed]
- Baseline: [working folder and exact command]
- Improved version: [working folder, command and settings]
- Validation: [commands for both output files]

## Full dataset results

| Run | PDFs processed | Passages written | Validator result |
| --- | ---: | ---: | --- |
| Starter | [count] | [count] | [message] |
| Improved | [count] | [count] | [message] |

[Explain why the number of passages changed or stayed the same. Mention any skipped pages.]

## What I learned

[How did you keep the correct Page IDs? Describe one limitation or a case your approach could get wrong.]

## AI assistance disclosure

[Name the tools you used, what they helped with and what you checked yourself, or write None.]
```

## Open the pull request

- Use a title like `[Task 03] Submission - IIT2025123` with your own roll number.
- Start the [PR description](../../.github/PULL_REQUEST_TEMPLATE.md) with `Issue : #<actual-issue-number>`. Copy the number from the published issue URL into both the PR and report. The task number stays `03`.
- Complete **Learnings** and **AI Assistance Disclosure**. Write `None` if you used no AI tools.
- Check **Files changed** for exactly one report. Follow the [contribution guide](../../CONTRIBUTING.md).
