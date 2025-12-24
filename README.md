# Trackzio – Data Scraping & LLM Enrichment Assignment

## Overview
This project implements an end-to-end data pipeline that scrapes antique item data from public sources, cleans and normalizes the data, enriches it using an LLM, and outputs an AI-ready structured dataset.

The focus is on scraping robustness, data quality, conservative LLM reasoning, and sound engineering judgment.

---

## 1. Data Source

**Primary Source:** LiveAuctioneers (public category and item pages)

Categories covered:
- Furniture
- Ceramics & Pottery
- Lighting

**Why LiveAuctioneers**
- Fully public (no login or paywall)
- Static HTML suitable for automated scraping
- Rich antique descriptions
- Real-world data variability across sellers and auction houses

---

## 2. Scraping Approach

**Libraries Used**
- requests
- BeautifulSoup

**Process**
1. Scrape category pages to collect item URLs (with pagination)
2. Deduplicate URLs using a set
3. Visit individual item pages
4. Extract raw fields
5. Apply rate limiting between requests

**Pagination**
- Handled using page query parameters
- Pagination depth configurable

**Rate Limiting**
- 1–2 second delay per request
- Prevents blocking and ensures ethical scraping

**Robustness**
- Fallback selectors for non-uniform pages
- Partial records allowed
- Pipeline continues on individual failures

**Raw Fields Extracted**
- source_url
- item_title
- category
- description_raw
- images
- listed_price
- currency
- seller_location

---

## 3. LLM-Based Data Enrichment

**Model**
- Local LLM (Mistral) running via Ollama inside Docker
- Exposed as an HTTP API

**Why Local LLM**
- Zero API cost
- Full control over inference
- No data leaves the system
- Scales horizontally

**Prompt Strategy**
- Uses item title + description
- Conservative inference
- Returns structured JSON only
- Unknown values used when confidence is low

**Enriched Fields**
- era_or_time_period
- estimated_year_range
- region_of_origin
- functional_use
- material
- style
- short_ai_summary
- confidence_score (0–1)

**Confidence Scoring**
- Strong signals: 0.7–0.9
- Partial inference: 0.4–0.6
- Weak inference: ≤ 0.3

---

## 4. Data Cleaning & Normalization

- Text normalization
- Price conversion to numeric values
- Category standardization
- Deduplication using title + description
- Missing values handled gracefully

---

## 5. Final Dataset

The final enriched dataset is excluded from GitHub due to file size constraints.

**Dataset Download:**  
👉 *[(Add your Google Drive / OneDrive link here)](https://drive.google.com/file/d/1X7qcdtlOUYkl4BizWwGlmuPYMKlwLdZ3/view?usp=sharing)*

---

## 6. Assumptions & Limitations

**Assumptions**
- Era and origin inferred only when text signals exist
- Decorative use assumed if no function specified
- USD used as default currency

**Limitations**
- No JavaScript-rendered sources
- No image-based inference
- Metadata availability varies per listing

---

## 7. Scaling to 50k–100k Items

- Async scraping (Scrapy / Playwright)
- Proxy rotation and retries
- Batch LLM enrichment
- Result caching
- Parquet storage on S3
- Worker queues for parallel enrichment

---

## Conclusion

This pipeline demonstrates a realistic production approach to data scraping and LLM enrichment, prioritizing correctness, robustness, and explainable AI over over-engineering.

