import requests
import json
import time
import os

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "mistral"

# ---------- LLM FUNCTION ----------
def enrich_with_llm(title, description):
    prompt = f"""
You are an expert antique historian.

Infer attributes conservatively.
If information is insufficient, return "unknown".

Return STRICT JSON with exactly these keys:
era_or_time_period
estimated_year_range
region_of_origin
functional_use
material
style
short_ai_summary
confidence_score

Rules:
- Avoid overly precise guesses
- confidence_score must be between 0 and 1

Title: {title}
Description: {description}
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    try:
        r = requests.post(OLLAMA_URL, json=payload, timeout=90)
        raw = r.json()["response"].strip()

        # Extract JSON safely
        start = raw.find("{")
        end = raw.rfind("}") + 1
        data = json.loads(raw[start:end])

        # Clamp confidence
        data["confidence_score"] = min(
            max(float(data.get("confidence_score", 0.3)), 0.0),
            1.0
        )

        return data

    except Exception:
        return {
            "era_or_time_period": "unknown",
            "estimated_year_range": "unknown",
            "region_of_origin": "unknown",
            "functional_use": "decor",
            "material": "unknown",
            "style": "unknown",
            "short_ai_summary": "Insufficient information to confidently determine historical attributes.",
            "confidence_score": 0.3
        }

# ---------- PIPELINE RUNNER (THIS WAS MISSING) ----------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

INPUT_FILE = os.path.join(DATA_DIR, "cleaned_items.json")
OUTPUT_FILE = os.path.join(DATA_DIR, "final_items.json")

with open(INPUT_FILE, "r", encoding="utf-8") as f:
    items = json.load(f)

final_items = []

for idx, item in enumerate(items, start=1):
    print(f"Enriching item {idx}/{len(items)}")

    enrichment = enrich_with_llm(
        item.get("item_title"),
        item.get("description_raw")
    )

    final_item = {**item, **enrichment}
    final_items.append(final_item)

    time.sleep(0.5)  # rate limit LLM calls

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(final_items, f, indent=2)

print(f"\nEnriched {len(final_items)} items saved to {OUTPUT_FILE}")
