# Task 02 submission guide

Read [Explore the NCERT Biology Dataset](../../docs/issues/task-02.md) first. You’ll submit **one Markdown report** here. A reviewer should be able to run your script, check your totals and find the two pages you describe.

## 1. Build and run your script in your own repository

1. Use Python **3.12.10**. If you choose PyMuPDF, follow the [Starter Pack setup](../../starter/README.md) through the dataset download. Stop before text extraction.
2. Create a script such as `explore_dataset.py`. Start with *The Living World*. Can your script open it and count 9 pages? Once that works, use a loop to check every chapter.
3. In your README, explain how to install the packages, locate the three inputs below and run your script. Let the reviewer supply their own paths.
4. Run your script with the original PDFs. Save your totals and any problems it reports. Run it again with an empty folder for the PDFs and the same two files under `data/`. Record the missing-file message. Leave the originals untouched.

### Which files do I read?

| Input | What to look for |
| --- | --- |
| [data/manifest.json](../../data/manifest.json) | The chapter list. Read this file once with `json.load`. In `documents`, each chapter has a `class`, `document_id`, `relative_path` and `physical_page_count`. |
| [data/pages.jsonl](../../data/pages.jsonl) | The page list, also called the registry. Read one line at a time with `json.loads`. Each line connects a `page_id` to a `document_id` and a `physical_page_number`. |
| `NCERT_RAG_DATA/` | The downloaded PDFs. Leave the extra `manifest.json` inside this folder alone. Use the chapter list under `data/` for this task. |

Two common mistakes are counting from zero and joining the dataset folder twice. The first physical page is **1**. A manifest `relative_path` already begins with `NCERT_RAG_DATA/`, so resolve it from the folder containing that directory. Read the [Page ID guide](../../docs/page-ids.md) for an example.

## 2. Choose two pages and write your report

Choose one Page ID from each class. Look up each one in `data/pages.jsonl`, find the matching chapter in `data/manifest.json` and open the PDF at that position. Describe something you noticed, such as a diagram or a heading. You can do this part by hand.

On a branch of your fork, create `submissions/task-02/<college-roll-number>.md`. For example, a student with roll number `IIT2025123` would create `submissions/task-02/IIT2025123.md`. Leave this shared README unchanged.

Copy the text inside the block. Replace every placeholder, including the square brackets, with your own details and results. Keep the field names exactly as written.

```markdown
# Task 02 — Explore the NCERT Biology Dataset

- **Name:** [your name]
- **College Name:** [your college]
- **College Roll Number:** [your roll number]
- **Task Number:** Task 02
- **GitHub Issue:** #[actual GitHub issue number]
- **Implementation Repository:** [HTTPS URL of your GitHub repository]

## Approach

[Explain how your script counted the pages in each PDF and checked the page list.]

## How to run

- Python version: [version]
- Input locations: [where to put the PDFs and the two public metadata files]
- Install command: [exact command]
- Run command: [exact command from your implementation repository]

## Results

Dataset version: [copy corpus_version from data/manifest.json]

| Collection | PDFs opened | Physical pages counted |
| --- | ---: | ---: |
| Class 11 | [count] | [count] |
| Class 12 | [count] | [count] |
| Total | [count] | [count] |

- Missing PDFs or incorrect page counts: [list problems or write None]
- Unique Page IDs: [count]
- Missing or duplicate page positions and duplicate IDs: [result]
- Empty-folder test: [command or steps and observed error]

## Two pages I checked

| Class | Document ID | Physical page | Official Page ID | What I saw in the PDF |
| --- | --- | ---: | --- | --- |
| 11 | [ID] | [position] | [full Page ID] | [brief observation] |
| 12 | [ID] | [position] | [full Page ID] | [brief observation] |

## What I learned

[Explain why the printed number alone may be ambiguous. Mention one thing you learned while checking the files.]

## AI assistance disclosure

[Name the tools and what they helped with, or write None.]
```

## 3. Open your pull request

Use a title like `[Task 02] Submission - IIT2025123` with your own roll number. Complete the [PR template](../../.github/PULL_REQUEST_TEMPLATE.md).

| Field | What to enter |
| --- | --- |
| First line of PR description | `Issue : #<actual-issue-number>` with the published GitHub issue number |
| Learnings | Describe one thing you learned from checking the dataset. |
| AI Assistance Disclosure | Name the tools you used and how they helped, or write `None`. |

The task number and GitHub issue number serve different purposes. Copy the number from the issue URL into both the PR's first line and the report's `GitHub Issue` field. Check **Files changed** for exactly one report. Keep PDFs, screenshots, extracted text and code out of this PR.
