import requests
from bs4 import BeautifulSoup
import time

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

def safe_text(el):
    try:
        return el.get_text(strip=True)
    except:
        return None

def scrape_item(url):
    try:
        r = requests.get(url, headers=HEADERS, timeout=15)
        if r.status_code != 200:
            print(f"Non-200 response ({r.status_code}) for {url}")

        soup = BeautifulSoup(r.text, "html.parser")

        # -------- TITLE (fallbacks) --------
        title = (
            safe_text(soup.select_one("h1")) or
            safe_text(soup.select_one("meta[property='og:title']"))
        )

        # -------- DESCRIPTION (fallbacks) --------
        description = (
            safe_text(soup.select_one("div[itemprop='description']")) or
            safe_text(soup.select_one("div.description")) or
            safe_text(soup.select_one("section"))
        )

        # -------- PRICE --------
        price = (
            safe_text(soup.select_one("span.price")) or
            safe_text(soup.select_one("span[data-testid='price']"))
        )

        # -------- CATEGORY --------
        category = safe_text(soup.select_one("a[href*='/c/']"))

        # -------- SELLER LOCATION --------
        seller_location = (
            safe_text(soup.select_one("span[itemprop='addressCountry']")) or
            safe_text(soup.select_one("span.location"))
        )

        # -------- IMAGES --------
        images = list({
            img.get("src")
            for img in soup.select("img")
            if img.get("src") and "liveauctioneers" in img.get("src")
        })

        item = {
            "source_url": url,
            "item_title": title,
            "category": category,
            "description_raw": description,
            "listed_price": price,
            "currency": "USD",
            "seller_location": seller_location,
            "images": images
        }

        time.sleep(1.5)
        return item

    except Exception as e:
        print(f"Hard failure for {url}: {e}")
        return {
            "source_url": url,
            "item_title": None,
            "category": None,
            "description_raw": None,
            "listed_price": None,
            "currency": "USD",
            "seller_location": None,
            "images": []
        }
