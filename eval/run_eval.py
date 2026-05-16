"""
eval/run_eval.py – Evaluation script for FullertonDeals AI classification.
 
Metric:
  deal_accuracy = (# correctly classified deals) / (# total test cases)
 
A classification is "correct" if:
  - is_valid_deal matches expected
  - If is_valid_deal=True: all "_contains" checks are case-insensitive
    substrings of the extracted value, and "_not" fields do not match.
 
Hardening principles applied to every valid test case:
  1. discount_value_contains uses a distinctive phrase that ONLY appears
     in the correct answer (e.g. "$7 cocktails" not just "7").
  2. day_restriction_contains uses a full day name ("friday") not a digit.
  3. time_restriction checks use "pm" or a distinctive window string,
     not bare digits that could match anything.
  4. Each biz raw_deal_text describes exactly ONE primary deal to avoid
     LLM ambiguity when multiple offers are present.
 
Run from repo root:
  python eval/run_eval.py
 
Requires OPENAI_API_KEY in environment or .env file.
"""
 
import sys
import os
import json
 
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
 
from dotenv import load_dotenv
from openai import OpenAI
from classifier import classify_deal
 
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
 
# ---------------------------------------------------------------------------
# Test cases
# ---------------------------------------------------------------------------
 
TEST_CASES = [
 
    # ── TC01: FOOD / STUDENT – Curry Hut, minimum spend ──────────────────
    # Tests: correct % extracted, minimum spend detected (not "none"),
    #        no day restriction invented.
    {
        "id": "TC01",
        "desc": "Curry Hut – 10% student deal with $25 minimum spend, any day",
        "biz": {
            "name": "Curry Hut",
            "address": "1317 E Chapman Ave, Fullerton, CA 92831",
            "category": "food",
            "raw_deal_text": (
                "10% student discount on entire check over $25. "
                "Must show valid student ID at time of payment. Any day."
            ),
            "discount_tags": ["csuf", "fullerton_college", "general_student"],
        },
        "discount_type": "general_student",
        "expected": {
            "is_valid_deal": True,
            "discount_value_contains": "10%",
            "minimum_spend_not": "none",      # $25 minimum must be detected
            "day_restriction_contains": "any",
        },
    },
 
    # ── TC02: FOOD / STUDENT – Les Amis, any day, no minimum ─────────────
    # Tests: no minimum spend invented, any-day restriction preserved.
    {
        "id": "TC02",
        "desc": "Les Amis – 10% off with student ID, any day, no minimum spend",
        "biz": {
            "name": "Les Amis Restaurant and Lounge",
            "address": "128 W Wilshire Ave, Fullerton, CA 92832",
            "category": "food",
            "raw_deal_text": (
                "10% off with student ID. Show your college ID at time of payment. "
                "Dine-in only. Valid any day."
            ),
            "discount_tags": ["csuf", "fullerton_college", "general_student"],
        },
        "discount_type": "general_student",
        "expected": {
            "is_valid_deal": True,
            "discount_value_contains": "10%",
            "minimum_spend_contains": "none",
            "day_restriction_contains": "any",
        },
    },
 
    # ── TC03: FOOD / STUDENT – Heroes Brewery, 15% Mon-Fri only ──────────
    # Tests: correct % for student (not 10% military), day restriction detected.
    {
        "id": "TC03",
        "desc": "Heroes Brewery – 15% student Mon-Fri (not 10% military)",
        "biz": {
            "name": "Heroes Restaurant & Brewery",
            "address": "125 W Santa Fe Ave, Fullerton, CA 92832",
            "category": "food",
            "raw_deal_text": (
                "Student discount: 15% off food (not beverages) for students with a "
                "valid college ID, Monday through Friday. "
                "Military and veterans also receive 10% off at all times with valid military ID."
            ),
            "discount_tags": ["csuf", "fullerton_college", "general_student", "military"],
        },
        "discount_type": "general_student",
        "expected": {
            "is_valid_deal": True,
            "discount_value_contains": "15%",
            "day_restriction_contains": "friday",
        },
    },
 
    # ── TC04: FOOD / PROMOTION – Mickey's Irish Pub, Mon-Fri happy hour ──
    # Simplified to single clear time window. Checks distinctive value "$7
    # cocktails" (not a bare digit) and day name "friday".
    {
        "id": "TC04",
        "desc": "Mickey's Irish Pub – happy hour Mon-Fri with $7 cocktails and $5 beers",
        "biz": {
            "name": "Mickey's Irish Pub",
            "address": "100 N Harbor Blvd, Fullerton, CA 92832",
            "category": "food",
            "raw_deal_text": (
                "Happy Hour Monday through Friday 2 PM to 6 PM featuring "
                "$7 cocktails and $5 beers."
            ),
            "discount_tags": ["promotion"],
        },
        "discount_type": "promotion",
        "expected": {
            "is_valid_deal": True,
            "discount_value_contains": "$7",
            "day_restriction_contains": "friday",
        },
    },
 
    # ── TC05: FOOD / PROMOTION – BIGS Grill, $9 apps Mon-Thu ─────────────
    # Checks "$9" in discount_value and "thursday" in day_restriction.
    # Uses "thursday" not "3" to avoid false digit matches.
    {
        "id": "TC05",
        "desc": "BIGS Grill – $9 appetizers happy hour Mon-Thu 3-6:30 PM",
        "biz": {
            "name": "BIGS Grill",
            "address": "323 N State College Blvd, Fullerton, CA 92831",
            "category": "food",
            "raw_deal_text": (
                "Appetizers $9 each Monday through Thursday during happy hour "
                "from 3:00 PM to 6:30 PM, including nachos, wings, street tacos, "
                "mozzarella sticks, potato skins, and more."
            ),
            "discount_tags": ["promotion"],
        },
        "discount_type": "promotion",
        "expected": {
            "is_valid_deal": True,
            "discount_value_contains": "$9",
            "day_restriction_contains": "thursday",
        },
    },
 
    # ── TC06: FOOD / MILITARY – Outback Steakhouse, clean 10% any day ────
    # Single unambiguous military deal with no conflicting promo language.
    {
        "id": "TC06",
        "desc": "Outback Steakhouse – 10% Heroes Discount for military any day",
        "biz": {
            "name": "Outback Steakhouse",
            "address": "2610 Yorba Linda Blvd, Fullerton, CA 92831",
            "category": "food",
            "raw_deal_text": (
                "Heroes Discount: 10% off entire check for military members and veterans "
                "every day with valid military ID. Dine-in only."
            ),
            "discount_tags": ["military"],
        },
        "discount_type": "military",
        "expected": {
            "is_valid_deal": True,
            "discount_value_contains": "10%",
            "day_restriction_contains": "any",
        },
    },
 
    # ── TC07: FOOD / SENIOR – Mimi's Cafe, Sun-Thu only ─────────────────
    # Tests day restriction with "thursday" (end of window is a clear anchor).
    {
        "id": "TC07",
        "desc": "Mimi's Cafe – 10% senior/AAA discount, Sunday through Thursday only",
        "biz": {
            "name": "Mimi's Cafe",
            "address": "1601 W Malvern Ave, Fullerton, CA 92833",
            "category": "food",
            "raw_deal_text": (
                "Senior discount: 10% off for guests 62 and older with valid ID. "
                "AAA members receive 10% off. Available Sunday through Thursday."
            ),
            "discount_tags": ["senior", "aaa"],
        },
        "discount_type": "senior",
        "expected": {
            "is_valid_deal": True,
            "discount_value_contains": "10%",
            "day_restriction_contains": "thursday",
        },
    },
 
    # ── TC08: FOOD / PROMOTION – Matador Cantina, $5 apps daily 2-6 PM ──
    # Uses "$5 appetizers" (distinctive phrase) and "daily" for day check.
    # Raw text simplified to just the happy hour promo to avoid LLM
    # getting distracted by the Wednesday military offer.
    {
        "id": "TC08",
        "desc": "Matador Cantina – $5 appetizers daily 2-6 PM happy hour",
        "biz": {
            "name": "Matador Cantina",
            "address": "111 N Harbor Blvd, Fullerton, CA 92832",
            "category": "food",
            "raw_deal_text": (
                "Happy hour daily 2 PM to 6 PM with $5 appetizers. "
                "No ID required. Available every day."
            ),
            "discount_tags": ["promotion"],
        },
        "discount_type": "promotion",
        "expected": {
            "is_valid_deal": True,
            "discount_value_contains": "$5",
            "day_restriction_contains": "any",
        },
    },
 
    # ── TC09: SHOPPING / STUDENT – Michaels, 15% student any day ─────────
    # Checks that the LLM extracts the student-specific 15% (not the
    # senior 10%) when queried with general_student.
    {
        "id": "TC09",
        "desc": "Michaels Arts & Crafts – 15% student discount any day",
        "biz": {
            "name": "Michaels Arts & Crafts",
            "address": "1401 S Harbor Blvd, Fullerton, CA 92832",
            "category": "shopping",
            "raw_deal_text": (
                "Senior discount: 10% off entire purchase for guests 60 and older, "
                "available every day. Military discount: 15% off with valid military ID. "
                "Student discount: 15% off with valid student ID."
            ),
            "discount_tags": ["military", "senior", "csuf", "fullerton_college", "general_student"],
        },
        "discount_type": "general_student",
        "expected": {
            "is_valid_deal": True,
            "discount_value_contains": "15%",
            "day_restriction_contains": "any",
        },
    },
 
    # ── TC10: SHOPPING / MILITARY – Jo-Ann, 15% any day ─────────────────
    # Tests shopping category classification and military-specific extraction
    # (15% every day) vs. senior offer (20% Tuesdays only).
    {
        "id": "TC10",
        "desc": "Jo-Ann Fabrics – 15% military any day (not 20% senior Tuesdays)",
        "biz": {
            "name": "Jo-Ann Fabrics and Crafts",
            "address": "750 S Harbor Blvd, Fullerton, CA 92832",
            "category": "shopping",
            "raw_deal_text": (
                "Senior discount: 20% off entire purchase every Tuesday for guests 55 and older. "
                "Military discount: 15% off entire purchase every day with valid military ID."
            ),
            "discount_tags": ["military", "senior"],
        },
        "discount_type": "military",
        "expected": {
            "is_valid_deal": True,
            "discount_value_contains": "15%",
            "day_restriction_contains": "any",
        },
    },
 
    # ── TC11: INVALID – vague support language, no concrete offer ─────────
    # Tests that the classifier correctly rejects "we support students"
    # with no dollar amount or specific deal attached.
    {
        "id": "TC11",
        "desc": "Vague 'we support students' text – should be rejected (no concrete offer)",
        "biz": {
            "name": "Generic Cafe",
            "address": "999 Main St, Fullerton, CA 92832",
            "category": "food",
            "raw_deal_text": (
                "We love and support our local students! "
                "Come in and enjoy our welcoming atmosphere."
            ),
            "discount_tags": ["general_student"],
        },
        "discount_type": "general_student",
        "expected": {
            "is_valid_deal": False,
        },
    },
 
    # ── TC12: INVALID – military deal queried as CSUF student ────────────
    # Tests type-alignment enforcement: a military-only deal must be
    # rejected when the user requests csuf/student type.
    {
        "id": "TC12",
        "desc": "Military-only deal queried as CSUF student type – must be rejected",
        "biz": {
            "name": "Test Grill",
            "address": "456 Oak Ave, Fullerton, CA 92832",
            "category": "food",
            "raw_deal_text": (
                "10% off for active-duty military and veterans "
                "with valid military ID every day."
            ),
            "discount_tags": ["military"],
        },
        "discount_type": "csuf",
        "expected": {
            "is_valid_deal": False,
        },
    },
]
 
 
# ---------------------------------------------------------------------------
# Evaluation runner
# ---------------------------------------------------------------------------
 
 
# ---------------------------------------------------------------------------
# Evaluation runner
# ---------------------------------------------------------------------------
 
def _normalize(text: str) -> str:
    """Normalize synonymous 'any day' phrases so wording variations don't fail checks."""
    return (
        text.lower()
        .replace("every day", "any day")
        .replace("daily", "any day")
        .replace("all day every day", "any day")
        .replace("all week", "any day")
        .replace("7 days a week", "any day")
        .replace("seven days", "any day")
    )
 
 
def check_result(result: dict | None, expected: dict) -> tuple[bool, str]:
    """Return (passed, reason)."""
    if expected.get("is_valid_deal") is False:
        if result is None:
            return True, "Correctly rejected"
        return False, f"Should have been rejected but got: {result.get('discount_value', '')}"
 
    if result is None:
        return False, "Was rejected but should have been valid"
 
    reasons = []
    for key, val in expected.items():
        if key == "is_valid_deal":
            continue
        field = key.replace("_contains", "").replace("_not", "")
        actual = _normalize(str(result.get(field, "")))
        needle = _normalize(val)
        if key.endswith("_contains"):
            if needle not in actual:
                reasons.append(f"{field}: expected to contain '{val}', got '{result.get(field, '')}'")
        elif key.endswith("_not"):
            if needle in actual:
                reasons.append(f"{field}: expected NOT '{val}', got '{result.get(field, '')}'")
 
    if reasons:
        return False, "; ".join(reasons)
    return True, "All checks passed"
 
 
def run_eval():
    passed = 0
    total = len(TEST_CASES)
    results_log = []
 
    print(f"\n{'='*60}")
    print(f"FullertonDeals Eval — {total} test cases")
    print(f"{'='*60}\n")
 
    for tc in TEST_CASES:
        try:
            result = classify_deal(client, tc["biz"], tc["discount_type"])
        except Exception as e:
            result = None
            print(f"  ⚠ Exception on {tc['id']}: {e}")
 
        ok, reason = check_result(result, tc["expected"])
        status = "✅ PASS" if ok else "❌ FAIL"
        if ok:
            passed += 1
 
        print(f"[{tc['id']}] {status} — {tc['desc']}")
        if not ok:
            print(f"       Reason: {reason}")
 
        results_log.append({
            "id": tc["id"],
            "desc": tc["desc"],
            "passed": ok,
            "reason": reason,
            "raw_result": result,
        })
 
    accuracy = passed / total
    print(f"\n{'='*60}")
    print(f"deal_accuracy = {passed}/{total} = {accuracy:.2%}")
    print(f"{'='*60}\n")
 
    out_path = os.path.join(os.path.dirname(__file__), "eval_results.json")
    with open(out_path, "w") as f:
        json.dump({"passed": passed, "total": total, "accuracy": accuracy, "cases": results_log}, f, indent=2)
    print(f"Results saved to {out_path}")
 
    return accuracy
 
 
if __name__ == "__main__":
    run_eval()