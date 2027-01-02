# Task 02 — Explore the NCERT Biology Dataset

- **Name:** Saurav Kumar Singh
- **College Name:** KIIT
- **College Roll Number:** sauravkrsingh19
- **Task Number:** Task 02
- **GitHub Issue:** #40
- **Implementation Repository:** https://github.com/sauravkrsingh19/ragunderpressure-task02

## Approach

I wrote explore_dataset.py, which loads data/manifest.json once with json.load to get the chapter list, then reads data/pages.jsonl line by line with json.loads to build a registry keyed by (document_id, physical_page_number). For each manifest entry it resolves relative_path against the folder containing NCERT_RAG_DATA (physical page numbers start at 1), opens the PDF with PyMuPDF and counts pages, then checks that every physical page 1..N has a registry entry. Finally it counts unique Page IDs and scans for missing PDFs, page-count mismatches, missing page positions and duplicate IDs/positions.

## How to run

- Python version: 3.12.3
- Input locations: PDFs in NCERT_RAG_DATA/ (downloaded from the Google Drive folder in data/README.md), metadata files in data/
- Install command: pip install PyMuPDF==1.28.2
- Run command: python explore_dataset.py /path/to/NCERT_RAG_DATA

## Results

Dataset version: ncert-bio-v1

| Collection | PDFs opened | Physical pages counted |
| --- | ---: | ---: |
| Class 11 | 19 | 252 |
| Class 12 | 13 | 228 |
| Total | 32 | 480 |

- Missing PDFs or incorrect page counts: None
- Unique Page IDs: 480
- Missing or duplicate page positions and duplicate IDs: None
- Empty-folder test: ran the same script with an empty NCERT_RAG_DATA folder; it reported all 32 PDFs as MISSING PDF and exited without counting pages.

## Two pages I checked

| Class | Document ID | Physical page | Official Page ID | What I saw in the PDF |
| --- | --- | ---: | --- | --- |
| 11 | kebo101 | 3 | ncert-bio-v1-C11-BIO-CH01-kebo101-P0003 | Page 3 of "The Living World" opens with the chapter's reflective intro text about the diversity of living organisms and their habitats, plus several figures. |
| 12 | lebo101 | 3 | ncert-bio-v1-C12-BIO-CH01-lebo101-P0003 | Page 3 of "Sexual Reproduction in Flowering Plants" continues the intro about flowers existing to aid sexual reproduction, with diagrams of floral parts. |

## What I learned

The printed page number inside a PDF is not the same as the physical page position - front matter and unnumbered pages shift everything, which is why the dataset tracks physical_page_number separately from any printed label. I also learned that matching must be done on (document_id, physical_page_number) pairs, not on page_id strings alone, because the registry is the only place that binds a Page ID to an exact PDF position.

## AI assistance disclosure

Devin (AI coding assistant) helped draft explore_dataset.py, the README and this report; I reviewed the output, ran the script against the downloaded dataset and verified the totals myself.
