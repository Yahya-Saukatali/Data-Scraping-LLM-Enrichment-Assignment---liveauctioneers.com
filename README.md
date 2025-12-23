Trackzio – Data Scraping & LLM Enrichment Assignment
Candidate: Yahya
Role: Data Scraping & LLM Enrichment Engineer
Stage: Post–Round 1 Assignment

1. Sources Used and Why
Primary Source
LiveAuctioneers (public category and item pages)
Categories scraped:


Furniture


Ceramics & Pottery


Lighting


Reason for Selection


Fully public pages (no login / no paywall)


Static HTML suitable for automated scraping


Rich antique-focused listings with detailed descriptions


Realistic data variability across sellers and auction houses



Note: Etsy search pages were initially explored but found to be JavaScript-rendered and bot-protected for non-browser clients. LiveAuctioneers was chosen to ensure scraping robustness and correctness, aligning with production constraints.


2. Scraping Approach
Libraries / Tools Used


requests – HTTP requests


BeautifulSoup – HTML parsing


Python standard libraries (time, os, json)


High-Level Flow


Scrape category listing pages to collect item URLs


Deduplicate URLs using a set


Visit individual item pages


Extract raw fields


Apply rate limiting between requests


Pagination Handling


Category pages are paginated using a ?page= parameter


Multiple pages per category are scraped


Pagination depth is configurable


Rate Limiting / Delays


1–2 second delay between requests


Prevents server overload and reduces risk of blocking


Simulates production-friendly crawling behavior


Robustness Measures


Fallback selectors for non-uniform page layouts


Partial records allowed (missing fields do not fail the pipeline)


Non-200 responses handled gracefully


Script continues execution even if individual items fail


Raw Fields Extracted


source_url


item_title


category


description_raw


images


listed_price


currency


seller_location



3. LLM-Based Data Enrichment (Key Evaluation Area)
Objective
Transform unstructured titles and descriptions into structured, AI-ready attributes while avoiding hallucination.
Model Used


Mocked LLM enrichment function (logic structured to be directly replaceable with OpenAI / Gemini / Claude / local models)


This approach keeps the pipeline reproducible while demonstrating prompt design and reasoning clearly.
Example Prompt (Conceptual)
diffCopy codeYou are an expert antique historian.

Given the item title and description below, infer attributes only when reasonably confident.
If unsure, return "unknown".

Return JSON with:
- era_or_time_period
- estimated_year_range
- region_of_origin
- functional_use
- material
- style
- short_ai_summary (2–3 sentences)
- confidence_score (0–1)

Title: {item_title}
Description: {description}

Enriched Fields


era_or_time_period


estimated_year_range


region_of_origin


functional_use


material


style


short_ai_summary


confidence_score


Reasoning & Guardrails


Inference based only on textual signals


Conservative defaults ("unknown") when evidence is weak


Confidence scores reduced for inferred or ambiguous fields


No overly precise or fabricated details


Cost vs Quality Tradeoff


Lightweight model suitable for high-volume enrichment


Conservative prompting reduces rework and hallucination


Batch processing preferred over per-item synchronous calls


This balances enrichment quality with scalability and cost control.

4. Assumptions & Limitations
Assumptions


Era and origin inferred only when explicitly suggested by text


Decorative use assumed when no functional use is stated


Currency assumed as USD based on platform norms


Limitations


No JavaScript-rendered sources scraped


Image-based inference not performed


Some listings provide minimal metadata


These tradeoffs were made intentionally to prioritize correctness and robustness.

5. Scaling to 50k–100k Items
To scale this pipeline:


Use async scraping frameworks (Scrapy / Playwright)


Add proxy rotation and retry logic


Batch LLM enrichment requests


Cache enrichment results to avoid repeat costs


Store data in Parquet format on S3


Parallelize enrichment using worker queues (Celery / Kafka)


The current design scales horizontally without changing core logic.

6. Deliverables


Source code (scraping, cleaning, enrichment scripts)


Final enriched dataset (final_items.json)


This README



7. Conclusion
This project demonstrates a production-style data pipeline with:


Robust and ethical scraping


Clean, structured datasets


Conservative and explainable LLM enrichment


Strong engineering judgment over over-engineering


The approach closely mirrors real-world data workflows at Trackzio.


## Final Dataset

The final enriched dataset (`final_items.json`) is available here:

[Download Dataset](https://drive.google.com/file/d/1PSlNFk8B0I4cpFNsnRp4KBGL79zY6vHg/view?usp=sharing)

The dataset is excluded from the GitHub repository due to file size limits.

