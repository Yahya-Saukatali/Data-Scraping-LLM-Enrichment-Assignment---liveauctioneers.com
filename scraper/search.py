import requests
from bs4 import BeautifulSoup
import time

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

def get_item_urls(search_url, max_pages=3):
    urls = set()

    for page in range(1, max_pages + 1):
        page_url = f"{search_url}?page={page}"
        print(f"Scraping: {page_url}")

        r = requests.get(page_url, headers=HEADERS, timeout=15)
        soup = BeautifulSoup(r.text, "html.parser")

        # LiveAuctioneers listing links
        for a in soup.select("a[href*='/item/']"):
            href = a.get("href")
            if href:
                urls.add("https://www.liveauctioneers.com" + href)

        time.sleep(1.5)

    return list(urls)
