import os
import json
from flask import Flask, render_template, request, jsonify
from openai import OpenAI
from dotenv import load_dotenv
from deals_db import DEALS_DATABASE
from classifier import classify_deal, rank_deals
 
load_dotenv()
 
app = Flask(__name__)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
 
# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------
 
@app.route("/")
def index():
    return render_template("index.html")
 
 
@app.route("/search", methods=["POST"])
def search():
    """
    POST /search
    Body: { "discount_type": str, "category": str }
    Returns: { "results": [...] }
 
    Flow (app.py:25-70):
      1. Receive user filters (discount_type, category).
      2. Pre-filter DEALS_DATABASE by discount_type and category.
      3. For each candidate, call classify_deal() to verify and extract fields.
      4. rank_deals() reorders results by deal quality and adds a summary.
      5. Return JSON to the frontend.
    """
    data = request.get_json(force=True)
    discount_type = data.get("discount_type", "any")
    category = data.get("category", "any")
 
    if not discount_type or not category:
        return jsonify({"error": "Missing discount_type or category"}), 400
 
    # Step 1 – lightweight pre-filter (no LLM)
    candidates = _prefilter(discount_type, category)
 
    if not candidates:
        return jsonify({"results": [], "message": "No matching deals found. Try broader filters!"})
 
    # Step 2 – LLM classification + extraction (classifier.py)
    classified = []
    for biz in candidates:
        try:
            result = classify_deal(client, biz, discount_type)
            if result:
                classified.append(result)
        except Exception as e:
            app.logger.warning(f"classify_deal failed for {biz['name']}: {e}")
 
    if not classified:
        return jsonify({"results": [], "message": "Couldn't verify any deals. Try different filters."})
 
    # Step 3 – LLM ranking + summary (classifier.py)
    try:
        ranked = rank_deals(client, classified, discount_type, category)
    except Exception as e:
        app.logger.warning(f"rank_deals failed: {e}")
        ranked = classified
 
    return jsonify({"results": ranked})
 
 
# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
 
def _prefilter(discount_type: str, category: str) -> list[dict]:
    """
    Pure-Python filter. discount_type and category support 'any' as wildcard.
    """
    results = []
    for biz in DEALS_DATABASE:
        dt_match = (
            discount_type == "any"
            or discount_type in biz.get("discount_tags", [])
        )
        cat_match = (
            category == "any"
            or category == biz.get("category", "")
        )
        if dt_match and cat_match:
            results.append(biz)
    return results
 
 
# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------
 
if __name__ == "__main__":
    app.run(debug=True, port=5000)
 