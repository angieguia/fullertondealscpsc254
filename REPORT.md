REPORT.md — FullertonDeals

Part 1: What & Why
FullertonDeals is a web app for people in Fullerton, California who want to find real, actionable discounts and promotions at local establishments. The user picks a category — Food & Drink or Shopping & Services — and a deal type: CSUF Titan ID, Fullerton College student, general student, military/veteran, senior (55+), AAA/AARP, or general promotion (happy hours, daily specials, Taco Tuesdays, and similar time-based offers that require no ID). The app returns an ai and user verified, ranked list of matching deals with structured details: the exact discount value, day restrictions, time windows, minimum spend, and any other notable conditions.
AI behavior is difficult because every business writes deals differently and discounts/promotions wildly vary across prices, times, etc. A restaurant may say “10% off for CSUF students Monday–Friday over $25,” while another restaurants says "10% off with valid college ID Monday through Thursday". Some stores even combine several discounts, like military, and student deals. Businesses constantly phrase promotions in new ways and the AI could fail to understand hidden restrictions or newer promotion types that are not simple percentage discounts. For example, happy hour specials depend on time windows and item prices instead of IDs or categories. Overall, it struglled to handle classification, extraction, and ranking perfectly.

Part 2: Iterations
V1
Change: One prompt was used to classify deals and extract information in a single AI call. There was no rule to first check if the text actually contained a real discount.
Motivating example (TC11): The sentence “We support our local CSUF students!” was marked as a valid student discount even though no discount was mentioned. The AI incorrectly created an “implied student discount.”
Delta: deal_accuracy = 10/12 = 83.3%
Conclusion: Without a strict validation step, the AI tried to guess discounts from welcoming language. This caused false positives. The next version added a rule that a deal is only valid if the text clearly includes a percentage, dollar amount, free item, or another explicit offer.

V2
Change: Rewrote classifier.py with two new rules: (1) is_valid_deal = false if the text only contains support language with no concrete offer, and (2) is_valid_deal = false if the deal clearly does not match the requested discount type. Also added "Be conservative. When in doubt, set is_valid_deal = false."
Motivating example (TC12): A military-only deal saying “10% off for active-duty military with valid military ID every day” was still marked as valid when the requested discount type was CSUF student discounts. The AI treated any discount as acceptable even though it did not apply to students.
Delta: deal_accuracy = 11/12 = 91.6%
Conclusion: The new validation rules fixed most hallucination problems and improved accuracy. However, the AI still struggled with some multi-discount entries and sometimes extracted the wrong percentage from the wrong offer.

V3
Change: The evaluator was improved with a _normalize() helper that treats similar phrases as the same before comparing results.
Motivating example (TC06): The Outback Steakhouse deal text used the phrase “every day,” and the LLM correctly returned “every day.” However, the test expected “any day,” so the answer was marked wrong even though both phrases mean the same thing.
Delta: deal_accuracy = 12/12 = 100%
Conclusion: The normalization fix made evaluation more accurate by accepting different wording with the same meaning.

Part 3: Code Walkthrough
User action: toggles "Food & Drink", selects "CSUF (Titan ID)", clicks Find Deals.

templates/index.html (doSearch(), line ~175): The user's toggle state is stored in the JS variable selectedCategory (updated by setCategory() when a toggle button is clicked). On search, the browser POSTs { discount_type: "csuf", category: "food" } to /search. The button is disabled and a spinner is shown while the request is in flight.
app.py:37 (search() route): Flask receives the JSON body and extracts discount_type = "csuf" and category = "food".
app.py:77 (_prefilter()): A pure-Python loop over all 68 entries in DEALS_DATABASE (deals_db.py). Each entry is checked: does "csuf" appear in biz["discount_tags"]? Does biz["category"] == "food"? This narrows the full database to a handful of candidates with zero API calls and zero latency cost.
app.py:54 → classifier.py:66 (classify_deal()): For each candidate, the LLM is called with CLASSIFY_SYSTEM_V3 as the system prompt and the business name, address, category, raw deal text, and requested discount type as the user message. Temperature is 0 for deterministic extraction. The response is stripped of any accidental markdown fences and parsed as JSON. If is_valid_deal is false or parsing fails, the deal is silently dropped and the loop continues — one bad classification never crashes the whole request.
app.py:64 → classifier.py:120 (rank_deals()): All verified deals are bundled into a single second LLM call using RANK_SYSTEM_V3. The ranker sees the full set at once, reorders by deal value (higher percentage first, fewer restrictions preferred), and adds a summary field — one punchy sentence per deal explaining why it's worth grabbing.
app.py:70: The ranked list is returned as JSON. The frontend's renderResults() (index.html, line ~215) builds deal cards with pills for discount value, day restriction, time window, and minimum spend.

Design decision: Separate LLM calls for classification and ranking. Originally, it was a single prompt that classifies and ranks in one pass. This was rejected because ranking requires a larher view of all candidates simultaneously, while classification is inherently per-item. A combined prompt caused the model to re-evaluate individual deals in the context of others, producing inconsistent field values across runs. Keeping them separate means each call has a single, narrow job.

Part 4: AI Disclosure & Safety
I used Claude as a coding assistant to help build this project, including organizing files and creating the HTML template. During development, I ran into a few issues that I had to fix manually.

First, the classifier prompt had a problem where the AI sometimes invented discounts just from friendly or supportive wording. This happened because there was no rule checking if a real deal actually existed. After reviewing the results, I fixed this by adding rules that require a clear discount like a percentage, dollar amount, or free item, and by rejecting deals that don’t match the requested type.

Second, the evaluation checker was too strict. It used exact string matching, so answers like “every day” were marked wrong when the test expected “any day,” even though they mean the same thing. I fixed this by using substring matching and adding a _normalize() function to treat similar phrases as equal.

Third, the database had errors where some restaurants were outside Fullerton or were closed. I manually checked and cleaned the dataset.

Safety risks:
The main risk is hallucination, where the AI could add fake restrictions that are not in the original deal. To reduce this, the system uses a curated local database and strict prompt rules so it only extracts from real text. Another risk is outdated information since deals can change over time, so users should still verify before visiting. A third risk is prompt injection. A malicious entry could try to override instructions. To prevent this, the system prompt includes a prompt injection defense that treats deal text as data only and ignores any instructions inside it.