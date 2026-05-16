FullertonDeals
AI-powered discount and promotion finder for Fullerton, CA establishments.
Residents and students in Fullerton can filter by discount type and category (food & drink or shopping & services) to get an AI-verified and User-verified, ranked list of real local deals — student discounts, military discounts, senior deals, AAA/AARP offers, and general promotions like happy hours and daily specials.

Setup
1. Clone the repo
bashgit clone https://github.com/angieguia/fullertondealscpsc254.git
cd files
2. Create and activate a virtual environment
bashpython3 -m venv venv
source venv/bin/activate
On Windows:
bashpython -m venv venv
venv\Scripts\activate
3. Install dependencies
bashpip install -r requirements.txt
4. Add your OpenAI API key
bashcp .env.example .env
Open .env and replace your_openai_api_key_here with your real key. Your key starts with sk-.

Run the app
bashpython app.py
Then open http://localhost:5000 in your browser.

Toggle a category: All, Food & Drink, or Shopping & Services.
Select a discount / deal type from the dropdown — options include CSUF (Titan ID), Fullerton College, general student, military/veteran, senior (55+), AAA/AARP, or general promotion (happy hour, daily specials, etc.).
Click Find Deals.

The app pre-filters the local database, calls the OpenAI API to verify and extract structured deal fields for each candidate, ranks results by deal value, and displays cards with discount amount, day/time restrictions, and minimum spend where applicable.

Run the eval
bashpython eval/run_eval.py
Runs 12 labeled test cases and prints deal_accuracy = passed/total. Results are saved to eval/eval_results.json.

Project structure
fullertondeals/
├── app.py           # Flask routes, pre-filter logic (discount_type + category)
├── classifier.py    # LLM classify_deal() + rank_deals()
├── deals_db.py      # 68 curated Fullerton deals (37 food, 31 shopping)
├── templates/
│   └── index.html   # Animated UI: category toggle, discount dropdown, deal cards
├── eval/
│   └── run_eval.py  # 12-case eval with deal_accuracy metric + synonym normalizer
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md

Grader notes

Only OPENAI_API_KEY is required in .env. No other services needed.
All data is local — no Pinecone, Supabase, or external vector DB.
Model: gpt-4o-mini for both classification and ranking.
The app starts and serves even if individual deal classifications fail — errors are caught per-item and logged.
The eval uses a _normalize() helper that maps synonyms like "every day" and "daily" to "any day" before string matching, making checks robust to valid wording variations in LLM output.