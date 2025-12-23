# How to Run the Pipeline

1. Collect item URLs  
   python scraper/collect_urls.py

2. Scrape item pages  
   python scraper/run_item_scraper.py

3. Clean & normalize data  
   python pipeline/clean.py

4. Enrich data using LLM logic  
   python pipeline/enrich.py
