import json
import re
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

RAW_FILE = os.path.join(DATA_DIR, "raw_items.json")
CLEAN_FILE = os.path.join(DATA_DIR, "cleaned_items.json")

def clean_text(text):
    if not text:
        return None
    text = re.sub(r"\s+", " ", text)
    return text.strip()

def clean_price(price):
    if not price:
        return None
    price = re.sub(r"[^\d.]", "", price)
    try:
        return float(price)
    except:
        return None

def normalize_category(cat):
    if not cat:
        return "Unknown"

    cat = cat.lower()
    if "furniture" in cat:
        return "Furniture"
    if "ceramic" in cat or "pottery" in cat:
        return "Ceramics"
    if "lamp" in cat or "lighting" in cat:
        return "Lighting"
    if "art" in cat or "painting" in cat:
        return "Decorative Art"
    return "Other"

with open(RAW_FILE, "r", encoding="utf-8") as f:
    items = json.load(f)

cleaned = []
seen = set()

for item in items:
    dedup_key = (
        item.get("item_title"),
        item.get("description_raw")
    )

    if dedup_key in seen:
        continue
    seen.add(dedup_key)

    cleaned_item = {
        "source_url": item.get("source_url"),
        "item_title": clean_text(item.get("item_title")),
        "category": normalize_category(item.get("category")),
        "description_raw": clean_text(item.get("description_raw")),
        "listed_price": clean_price(item.get("listed_price")),
        "currency": item.get("currency"),
        "seller_location": clean_text(item.get("seller_location")),
        "images": item.get("images") or []
    }

    cleaned.append(cleaned_item)

with open(CLEAN_FILE, "w", encoding="utf-8") as f:
    json.dump(cleaned, f, indent=2)

print(f"Cleaned {len(cleaned)} items saved to {CLEAN_FILE}")
