# [Task 02] Explore the NCERT Biology Dataset

**Beginner · Open for all · 20 points**

You can start here even if you skipped Task 01.

Imagine our Biology chatbot tells you, “The answer is on page 2.” Which book would you open? Which chapter? In this task, you’ll learn how to find the exact page behind a citation.

## 1. What to do

[Download the NCERT Biology PDFs](https://drive.google.com/drive/folders/1sBtIGsp5S-QEmpFrGldIeYEYgLQHDP06?usp=sharing) and follow the [folder setup guide](https://github.com/opencodeiiita/RAGUnderPressure/blob/main/data/README.md). Start by exploring **one chapter**.

1. Open `Class_11/Biology/The Living World.pdf` inside `NCERT_RAG_DATA`. Your PDF viewer should show **9 pages**.
2. Find *The Living World* in [data/manifest.json](https://github.com/opencodeiiita/RAGUnderPressure/blob/main/data/manifest.json). This is the list of chapters. It gives this PDF the document ID `kebo101` and an expected page count of 9.
3. Open [data/pages.jsonl](https://github.com/opencodeiiita/RAGUnderPressure/blob/main/data/pages.jsonl). This is the list of pages. Look for `kebo101` and physical page `2` on the same line. Its **Page ID** is `ncert-bio-v1-C11-BIO-CH01-kebo101-P0002`.

The **physical page number** tells you where a page sits in the PDF. Start at 1 for each file, even if the number printed on the page is different. A **Page ID** identifies one specific page across the whole collection.

## 2. What to build

Write a small **Python 3.12.10 script** in your own GitHub repository. It should print a summary in the terminal. Start with the chapter above, then repeat the checks for every chapter in the list.

- **Count the PDFs and pages.** Open each PDF with a Python library such as PyMuPDF. Compare its actual page count with `physical_page_count` in the chapter list. Print totals for each class and both classes together.
- **Check the Page IDs.** Each physical page should appear exactly once in the page list. For a 9-page PDF, look for positions 1 through 9. Check that no two pages share a Page ID.
- **Explain any problems.** Name the missing PDF, incorrect count, missing page or duplicate entry. Try running your script with an empty folder in place of the PDF folder. Keep both lists in place and record which missing file your script reports. Leave the original files unchanged.

A terminal summary is enough. You can save text extraction, search and chatbot development for later tasks.

## 3. Your final goal

**Show that the collection is complete and that someone else can find the same page as you.** Calculate these totals from the files, then compare your results with the table.

| Collection | PDFs opened | Pages counted |
| --- | ---: | ---: |
| Class 11 | 19 | 252 |
| Class 12 | 13 | 228 |
| **Total** | **32** | **480** |

With the original files, expect **480 unique Page IDs** and no missing pages, duplicates or count differences.

Now pick **one Page ID from Class 11 and one from Class 12**. For each, use the page list to find the document ID and physical page, then use the chapter list to find the PDF. Open that page and describe one thing you see in your own words. Explain why “page 2” alone wouldn’t help another student find it.

## 4. Submission guidelines

1. **In your own GitHub repository**, include your script and a README with setup steps and the exact command to run it. Keep PDFs and textbook content out of Git.
2. **In your fork of RAG Under Pressure**, copy the [Task 02 report template](https://github.com/opencodeiiita/RAGUnderPressure/blob/main/submissions/task-02/README.md) into `submissions/task-02/<college-roll-number>.md`. Include your code link, results, empty-folder test and two page observations.
3. **Open a pull request (PR)** with only that report. Use a title like `[Task 02] Submission - IIT2025123` with your own roll number. Put `Issue : #<actual-issue-number>` on the first line of the description. Use the number from this GitHub issue’s URL. Fill in **Learnings** and **AI Assistance Disclosure**. Write `None` if you used no AI tools.

Follow the [contribution guide](https://github.com/opencodeiiita/RAGUnderPressure/blob/main/CONTRIBUTING.md) and the common OpenCode submission cutoff. Please respond to review feedback within five days or request an extension.
