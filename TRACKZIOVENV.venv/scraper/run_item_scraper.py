import json
import os
from item_scraper import scrape_item

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

URL_FILE = os.path.join(DATA_DIR, "item_urls.txt")
OUTPUT_FILE = os.path.join(DATA_DIR, "raw_items.json")

items = []

with open(URL_FILE, "r", encoding="utf-8") as f:
    urls = [line.strip() for line in f.readlines()]

# Scrape ONLY first 40 items
for url in urls[:60]:
    try:
        print(f"Scraping item: {url}")
        items.append(scrape_item(url))
    except Exception as e:
        print("Error but continuing:", url)

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(items, f, indent=2)

print(f"\nSaved {len(items)} items to {OUTPUT_FILE}")
