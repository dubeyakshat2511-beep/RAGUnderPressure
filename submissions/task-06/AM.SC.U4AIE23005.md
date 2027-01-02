# Task 06 — Meaning Beats Words

- **Name:** Abhinav Nair
- **College Name:** Amrita Vishwa Vidyapeetham
- **College Roll Number:** AM.SC.U4AIE23005
- **Task Number:** Task 06
- **GitHub Issue:** #174
- **Implementation Repository:** https://github.com/Ohyesabhi28/rag-task06

## My dense and TF-IDF setup

- **Shared passage collection:** the starter extractor, one passage per PDF page, 480 passages from 32 PDFs, at most 1 page each.
- **Embedding model:** `BAAI/bge-small-en-v1.5` through `sentence-transformers` 3.3.1, 384 dimensions, maximum sequence length 512 tokens. 219 of the 480 passages are longer than that and are truncated.
- **Dense ranking method:** passages are encoded once; questions are encoded with the model card's query prefix. Vectors are L2-normalised and ranked by dot product (cosine similarity), ties broken by `passage_id`, top 10.
- **TF-IDF baseline:** scikit-learn 1.5.1 `TfidfVectorizer` with sublinear term frequency and English stop words, on the same file. Only passages scoring above zero are returned, so no match gives `[]`.
- **Empty and unfamiliar query handling:** both return `[]` for a blank query. For unfamiliar terms TF-IDF returns `[]`, while dense search still returns 10 passages because no threshold is applied.

## How to reproduce both runs

- Python and dependencies: Python 3.12.10; `pip install -r requirements.txt` in the implementation repository and `pip install -r starter/requirements.txt` in this project. The run used PyMuPDF 1.28.0, not the pinned 1.28.2.
- Corpus and benchmark: ncert-bio-v1 and text-v1
- Shared passage preparation: PDFs in `NCERT_RAG_DATA/`; `python scripts/extract_pages.py --output generated/task06-passages.jsonl`; 480 passages.
- TF-IDF retrieval: from this project's folder, `python ../rag-task06/retrieve.py --passages generated/task06-passages.jsonl --questions benchmarks/text/v1/questions.jsonl`; writes `generated/task06-tfidf-results.jsonl`.
- Dense retrieval: the same command also writes `generated/task06-dense-results.jsonl`.
- Validation and scoring: the four commands in `docs/issues/task-06.md`; each run had 60 valid rankings.
- Tests: `python -m pytest -q` in the implementation repository; 8 passed, including a paraphrase search (normal case) and blank and unfamiliar queries (edge cases).

## Side-by-side NCERT results

| Run | Answerable | Excluded | Missing results |
| --- | ---: | ---: | ---: |
| TF-IDF baseline | 50 | 10 | 0 |
| Sentence embeddings | 50 | 10 | 0 |

| Metric | TF-IDF baseline | Sentence embeddings | Difference (Dense − TF-IDF) |
| --- | ---: | ---: | ---: |
| Page Recall@1 | 0.6817 | 0.6250 | -0.0567 |
| Page Recall@3 | 0.8550 | 0.9017 | +0.0467 |
| Page Recall@5 | 0.9233 | 0.9483 | +0.0250 |
| Page Recall@10 | 0.9550 | 0.9850 | +0.0300 |

## Question-by-question comparison

| Case | Question ID | Labeled Page IDs | TF-IDF first matching rank & Recall@10 | Dense first matching rank & Recall@10 |
| --- | --- | --- | --- | --- |
| Dense beat TF-IDF | bio-text-v1-024 | ncert-bio-v1-C11-BIO-CH07-kebo107-P0003 | missed, 0.0 | 5, 1.0 |
| TF-IDF won or dense missed | bio-text-v1-055 | ncert-bio-v1-C11-BIO-CH04-kebo104-P0001 | 1, 1.0 | 9, 1.0 |

- **Where sentence embeddings won:** the question asks which external features distinguish male from female Indian bullfrogs. The page speaks of frogs, sexual dimorphism and how male frogs can be distinguished, with different word forms from the question. TF-IDF, which does no stemming, did not place the page in its top 10. Dense search put it fifth, although pages about other animal groups still ranked above it.
- **Where TF-IDF won or dense retrieval missed:** the question asks which level of organisation sponges, coelenterates and platyhelminths show. The answer page names all three groups, so exact words put it first. The page also covers a chapter introduction and classification in general, which probably dilutes its single embedding. Dense search preferred the next page, which continues the discussion of levels of organisation. This page is 324 tokens long, so truncation was not the cause.
- **Unfamiliar or unsupported query check:** for the made-up query `zorblaxin quintrasome`, TF-IDF returned nothing and dense search returned 10 passages with a top score of 0.599. Across the questions, the best dense score was 0.536–0.751 for unsupported ones and 0.615–0.858 for answerable ones. The ranges overlap, so a single score threshold would not separate them cleanly.

## What I learned

Dense search found more of the labeled pages by rank 3 and beyond, but TF-IDF was better at putting one first. With one passage per page, 219 passages exceed the model's token limit, so text near the end of those pages is not embedded. Next I would split pages into overlapping chunks that fit the limit and compare again.

## AI assistance disclosure

Claude Code wrote the retrievers and tests, ran the benchmark and drafted this report. I ran the tests (8 passed) and checked question bio-text-v1-055 against the textbook page.
