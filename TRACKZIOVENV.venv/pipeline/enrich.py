import json
import os
import time

# ---------- PATH SETUP ----------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

CLEAN_FILE = os.path.join(DATA_DIR, "cleaned_items.json")
FINAL_FILE = os.path.join(DATA_DIR, "final_items.json")
# --------------------------------


# ---------- MOCK LLM CALL ----------
# Replace this later with OpenAI / Gemini / Claude if desired
def llm_enrich(item_title, description):
    """
    Simulated LLM enrichment.
    Conservative defaults to avoid hallucination.
    """

    text = f"{item_title or ''} {description or ''}".lower()

    era = "unknown"
    year_range = "unknown"
    region = "unknown"
    material = "unknown"
    style = "unknown"
    use = "decor"
    confidence = 0.4

    if "19th" in text:
        era = "19th Century"
        year_range = "1800–1899"
        confidence = 0.7

    if "victorian" in text:
        era = "Victorian"
        year_range = "1837–1901"
        confidence = 0.8

    if "oak" in text:
        material = "wood"
        confidence = max(confidence, 0.6)

    if "porcelain" in text or "ceramic" in text:
        material = "porcelain"
        confidence = max(confidence, 0.6)

    if "french" in text:
        region = "France"
        confidence = max(confidence, 0.6)

    summary = (
        "This antique item appears to be a historical piece primarily valued for "
        "its craftsmanship, materials, and decorative appeal."
    )

    return {
        "era_or_time_period": era,
        "estimated_year_range": year_range,
        "region_of_origin": region,
        "functional_use": use,
        "material": material,
        "style": style,
        "short_ai_summary": summary,
        "confidence_score": round(confidence, 2)
    }
# ----------------------------------


with open(CLEAN_FILE, "r", encoding="utf-8") as f:
    items = json.load(f)

final_items = []

for item in items:
    enrichment = llm_enrich(
        item.get("item_title"),
        item.get("description_raw")
    )

    final_item = {
        **item,
        **enrichment
    }

    final_items.append(final_item)
    time.sleep(0.2)  # simulate API rate limit

with open(FINAL_FILE, "w", encoding="utf-8") as f:
    json.dump(final_items, f, indent=2)

print(f"Enriched {len(final_items)} items saved to {FINAL_FILE}")
