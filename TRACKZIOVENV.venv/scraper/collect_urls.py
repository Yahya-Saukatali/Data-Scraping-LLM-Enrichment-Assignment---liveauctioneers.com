import os
from search import get_item_urls

# -------- PATH FIX (IMPORTANT) --------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)
OUTPUT_FILE = os.path.join(DATA_DIR, "item_urls.txt")
# -------------------------------------

SEARCH_URLS = [
    "https://www.liveauctioneers.com/c/furniture/4/",
    "https://www.liveauctioneers.com/c/ceramics-and-pottery/7/",
    "https://www.liveauctioneers.com/c/lighting/8/"
]

all_urls = set()

for url in SEARCH_URLS:
    urls = get_item_urls(url, max_pages=3)
    print(f"Found {len(urls)} URLs from {url}")
    all_urls.update(urls)

print(f"\nTOTAL UNIQUE ITEM URLS: {len(all_urls)}")

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    for u in all_urls:
        f.write(u + "\n")

print(f"\nSaved URLs to: {OUTPUT_FILE}")
