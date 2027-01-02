# [Task 03] From PDFs to Knowledge

**Beginner · Open for all · 20 points**

Imagine searching for a biology concept and getting a page full of broken lines and repeated footers. How could you make that text easier to read while keeping the link to the original page?

**Your goal is to turn 32 Biology PDFs into clean, traceable passages for the next search task.** A passage is a piece of text saved with the ID of the page it came from. You can start here even if you missed the earlier tasks.

## 1. What to do

Follow steps 2–5 of the [Starter Pack](../../starter/README.md) to set up Python 3.12.10 and [download the PDFs](../../data/README.md). Open a terminal in the project folder containing `scripts/`. Start with one chapter, *Cell: The Unit of Life*.

```sh
python scripts/extract_pages.py --document-id kebo108 --output generated/task03-chapter.jsonl
```

Open the output in a text editor. Each line is one record. Expect **19 passages**. Compare the first record with the first page of the PDF. Find the text, its `passage_id`, and the original Page ID under `source_page_ids`. Look at the last line of text on a few pages. What repeats?

Now run the unchanged extractor on the full collection. This gives you a starting point for comparison, called the **baseline**.

```sh
python scripts/extract_pages.py --output generated/task03-baseline.jsonl
python scripts/validate_retrieval.py --passages generated/task03-baseline.jsonl
```

Expect **32 PDFs, 480 physical pages and 480 valid baseline passages**. These commands replace files with the same output name. Keep your improved output separate.

## 2. What to build

**We provide a [basic PDF extractor](../../starter/extraction/README.md). Run it as-is first.** The passages it produces in `generated/task03-baseline.jsonl` are your **baseline**. Keep this file so you can compare the same passages before and after your changes.

1. **Explore the baseline.** Read several passages alongside the original PDF pages. Look for places where the extracted text is hard to read or where unrelated topics have been grouped together.
2. **Find at least three different problems.** For each one, note the passage ID, the source Page ID and why the problem matters. The same footer appearing on three pages counts as one type of problem.
3. **Build and test a solution for each problem.** In your own GitHub repository, write Python code to process the baseline passages or improve your own copy of the extractor. Try each fix on a passage where you noticed the problem. Check that useful text and the correct Page IDs are preserved.

**Example** — Suppose a reprint notice appears at the end of every passage. You could remove it when it appears on the last line, then check that the final sentence is still there. For other ideas, look at how the extractor handles line breaks, headings and paragraph boundaries. Choose problems you can show in your own baseline.

If you split page 3 into two passages, give them different passage IDs. Both keep the same official Page ID because both came from page 3.

Apply your fixes to the full collection. Save the result locally as `generated/task03-improved.jsonl` in the project folder. Keep the original PDFs, metadata and baseline unchanged.

## 3. How to check your result

```sh
python scripts/validate_retrieval.py --passages generated/task03-improved.jsonl
```

- **Check the format.** Every passage needs a unique `passage_id`, the correct `document_id`, nonblank `text` and the official `source_page_ids`. Copy the IDs from the original records. Your passage count can change when you split or combine text.
- **Check the sources.** Staying on one page is the simplest option. A passage may use up to two adjacent pages from the same PDF, in order. Cite only pages that supplied text. See the [passage format](../retrieval-contract.md) and [Page ID guide](../page-ids.md).
- **Check each fix.** Compare the baseline and improved passages against the PDFs. Show a before-and-after example for each problem, covering at least two passages overall. One passage can illustrate multiple problems. Describe one limitation you noticed. The validator checks the file structure and references. You check whether the text still matches the PDF.

You’re done when a reviewer can reproduce your fixes for at least three distinct problems and trace each example back to the PDF. Search, model training and Recall scores come later.

## 4. How to submit

1. In your own repository, include your code, dependencies and a README with exact commands to reproduce both runs. Keep PDFs, screenshots and extracted text out of Git.
2. In your fork of this project, fill in the [Task 03 report](../../submissions/task-03/README.md). Submit only `submissions/task-03/<college-roll-number>.md`.
3. Follow the [contribution guide](../../CONTRIBUTING.md) and [PR template](../../.github/PULL_REQUEST_TEMPLATE.md). Use the actual GitHub issue number assigned to Task 03.

The common OpenCode submission cutoff applies. Please respond to review feedback within five days or request an extension.
