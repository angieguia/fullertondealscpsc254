"""
deals_db.py – Curated database of Fullerton-area establishment deals.
 
Discount tag values:
  "csuf"              – Requires CSUF Titan ID
  "fullerton_college" – Requires Fullerton College student ID
  "general_student"   – Any college student ID accepted
  "military"          – Active duty, veterans, first responders
  "senior"            – Typically 55+ or 60+, varies by place
  "aaa"               – AAA or AARP membership
  "promotion"         – Happy hour, daily specials, Taco Tuesday, etc. (no ID needed)
 
Category tag values:
  "food"     – Restaurants, bars, cafes, food halls
  "shopping" – Retail stores, services, entertainment
"""
 
DEALS_DATABASE: list[dict] = [
 
    # ══════════════════════════════════════════════════════════════
    # FOOD — CONFIRMED HAPPY HOUR / PROMOTIONS (real sources)
    # manually double checked and confirmed by user through website, instagram, yelp, etc.
    # ══════════════════════════════════════════════════════════════
 
    {
        "name": "Mickey's Irish Pub",
        "address": "100 N Harbor Blvd, Fullerton, CA 92832",
        "category": "food",
        "raw_deal_text": (
            "Happy Hour Monday through Friday 2 PM to 6 PM with specially-priced "
            "food and drinks. Reverse happy hour Sunday through Wednesday 8 PM to close "
            "with select $7 cocktails and $5 beers. Trivia every Tuesday at 7 PM."
        ),
        "discount_tags": ["promotion"],
        "website": "https://www.mickeyspuboc.com",
    },
    {
        "name": "BIGS Grill",
        "address": "323 N State College Blvd, Fullerton, CA 92831",
        "category": "food",
        "raw_deal_text": (
            "Happy Hour Monday through Friday 3:00 PM to 6:30 PM. "
            "Appetizers $9 each Monday through Thursday during happy hour, including "
            "nachos, wings, street tacos, mozzarella sticks, potato skins, and more."
        ),
        "discount_tags": ["promotion"],
        "website": "https://bigsfullerton.com",
    },
    {
        "name": "Matador Cantina",
        "address": "111 N Harbor Blvd, Fullerton, CA 92832",
        "category": "food",
        "raw_deal_text": (
            "Happy hour daily 2–6 PM with $5 appetizers. "
            "Taco Tuesday specials all day. "
            "Wednesday appreciation day for educators, military, fire, and police: "
            "30% off all food and 50% off wine bottles with valid ID. "
            "Service industry Mondays: 50% off all food and wine with service industry ID. "
            "Tequila Thursdays: 50% off premium tequilas over $10."
        ),
        "discount_tags": ["promotion", "military"],
        "website": "https://matadorcantina.com",
    },
    {
        "name": "Back Alley Bar & Grill",
        "address": "116 1/2 W Wilshire Ave, Fullerton, CA 92832",
        "category": "food",
        "raw_deal_text": (
            "Taco Tuesdays with discounted tacos. Happy hour specials nightly. "
            "Live bands and DJs regularly. Full-service kitchen open late."
        ),
        "discount_tags": ["promotion"],
        "website": "https://www.backalleydtf.com",
    },
    {
        "name": "The Cellar Restaurant",
        "address": "305 N Harbor Blvd, Fullerton, CA 92832",
        "category": "food",
        "raw_deal_text": (
            "Happy hour at the bar with discounted cocktails and wine. "
            "French American fine dining located in a historic cellar. "
            "Check website for current happy hour times."
        ),
        "discount_tags": ["promotion"],
        "website": "https://www.cellarfullerton.com",
    },
    {
        "name": "Revolucion 1910 Cantina",
        "address": "205 N Harbor Blvd, Fullerton, CA 92832",
        "category": "food",
        "raw_deal_text": (
            "$1 grilled or fried fish tacos with student ID. Show any valid college ID. "
            "Dine-in only, any day."
        ),
        "discount_tags": ["csuf", "fullerton_college", "general_student"],
        "website": "https://revolucion1910.com",
    },
    {
        "name": "Les Amis Restaurant and Lounge",
        "address": "128 W Wilshire Ave, Fullerton, CA 92832",
        "category": "food",
        "raw_deal_text": (
            "10% off with student ID. Show your college ID at time of payment. "
            "Dine-in only. Valid any day."
        ),
        "discount_tags": ["csuf", "fullerton_college", "general_student"],
        "website": "https://lesamisfullerton.com",
    },
    {
        "name": "Heroes Restaurant & Brewery",
        "address": "125 W Santa Fe Ave, Fullerton, CA 92832",
        "category": "food",
        "raw_deal_text": (
            "Student discount: 15% off food (not beverages) for students with a valid "
            "college ID, Monday through Friday. "
            "Military and veterans also receive 10% off at all times with valid military ID."
        ),
        "discount_tags": ["csuf", "fullerton_college", "general_student", "military"],
        "website": "https://heroesbrewery.com",
    },
    {
        "name": "Rutabegorz",
        "address": "211 N Pomona Ave, Fullerton, CA 92832",
        "category": "food",
        "raw_deal_text": (
            "Fullerton College and CSUF students get 10% off their meal with a valid "
            "student ID. Good any day, dine-in only."
        ),
        "discount_tags": ["csuf", "fullerton_college", "general_student"],
        "website": "https://rutabegorz.com",
    },
    {
        "name": "Curry Hut",
        "address": "1317 E Chapman Ave, Fullerton, CA 92831",
        "category": "food",
        "raw_deal_text": (
            "10% student discount on entire check over $25. "
            "Must show valid student ID at time of payment. Any day."
        ),
        "discount_tags": ["csuf", "fullerton_college", "general_student"],
        "website": "https://www.curryhutfullerton.com",
    },
    {
        "name": "Hopscotch Tavern",
        "address": "136 E Commonwealth Ave, Fullerton, CA 92832",
        "category": "food",
        "raw_deal_text": (
            "Happy hour Monday through Friday with discounted drinks and bar bites. "
            "Military appreciation: 10% off food for active duty, veterans, and "
            "first responders with valid ID, any day."
        ),
        "discount_tags": ["promotion", "military"],
        "website": "https://hopscotchtavern.com",
    },
    {
        "name": "Fullerton Brew Co",
        "address": "305 N Harbor Blvd, Fullerton, CA 92832",
        "category": "food",
        "raw_deal_text": (
            "Happy hour with discounted craft beer and bar food. "
            "Check website for current happy hour schedule."
        ),
        "discount_tags": ["promotion"],
        "website": "https://www.fullertonbrewco.com",
    },
    {
        "name": "Habibi's Cafe",
        "address": "2720 Nutwood Ave B, Fullerton, CA 92831",
        "category": "food",
        "raw_deal_text": (
            "Middle Eastern and American fusion cafe near CSUF campus. "
            "10% off for CSUF students with valid Titan ID, any day."
        ),
        "discount_tags": ["csuf", "general_student"],
        "website": "https://habibiscafe.com",
    },
    {
        "name": "Hidalgo's Cocina & Cocteles",
        "address": "109 E Wilshire Ave, Fullerton, CA 92832",
        "category": "food",
        "raw_deal_text": (
            "Taco Tuesday: $2 tacos all day Tuesdays. "
            "Student discount: 10% off with valid college ID Monday through Thursday."
        ),
        "discount_tags": ["csuf", "fullerton_college", "general_student", "promotion"],
        "website": "https://hidalgosfullerton.com",
    },
    {
        "name": "BJ's Restaurant & Brewhouse",
        "address": "1100 S Harbor Blvd, Fullerton, CA 92832",
        "category": "food",
        "raw_deal_text": (
            "10% military discount for active-duty military, veterans, and their "
            "immediate families with valid military ID. Available every day. "
            "Happy hour Mon–Fri with discounted Pizookies and appetizers."
        ),
        "discount_tags": ["military", "promotion"],
        "website": "https://bjsrestaurants.com",
    },
    {
        "name": "Lazy Dog Restaurant & Bar",
        "address": "800 S Harbor Blvd, Fullerton, CA 92832",
        "category": "food",
        "raw_deal_text": (
            "10% discount to military members and veterans every day with valid military ID or DD-214. "
            "Happy hour daily with discounted drinks and appetizers."
        ),
        "discount_tags": ["military", "promotion"],
        "website": "https://lazydogrestaurants.com",
    },
    {
        "name": "Outback Steakhouse",
        "address": "2610 Yorba Linda Blvd, Fullerton, CA 92831",
        "category": "food",
        "raw_deal_text": (
            "Heroes Discount: 10% off entire check for military members and veterans "
            "every day with valid military ID. Dine-in only."
        ),
        "discount_tags": ["military"],
        "website": "https://outback.com",
    },
    {
        "name": "Applebee's",
        "address": "700 W Commonwealth Ave, Fullerton, CA 92832",
        "category": "food",
        "raw_deal_text": (
            "10% military discount for active duty and veterans with valid proof of service, "
            "available every day. Happy hour with half-price appetizers and drink specials."
        ),
        "discount_tags": ["military", "promotion"],
        "website": "https://applebees.com",
    },
    {
        "name": "Chili's Grill & Bar",
        "address": "1308 S Harbor Blvd, Fullerton, CA 92832",
        "category": "food",
        "raw_deal_text": (
            "10% discount for guests 55 and older with valid ID. "
            "Military members and veterans also receive 10% off with valid military ID. "
            "Happy hour daily with 3 for $10 appetizers and drink specials."
        ),
        "discount_tags": ["military", "senior", "promotion"],
        "website": "https://chilis.com",
    },
    {
        "name": "Denny's",
        "address": "300 N Harbor Blvd, Fullerton, CA 92832",
        "category": "food",
        "raw_deal_text": (
            "Senior 55+ menu with discounted prices available all day. "
            "Military discount 10% off every day with valid military ID. "
            "AARP members receive 15% off their meal."
        ),
        "discount_tags": ["military", "senior", "aaa"],
        "website": "https://dennys.com",
    },
    {
        "name": "Mimi's Cafe",
        "address": "1601 W Malvern Ave, Fullerton, CA 92833",
        "category": "food",
        "raw_deal_text": (
            "Senior discount: 10% off for guests 62 and older with valid ID. "
            "AAA members receive 10% off. Available Sunday through Thursday."
        ),
        "discount_tags": ["senior", "aaa"],
        "website": "https://mimiscafe.com",
    },
    {
        "name": "Red Robin",
        "address": "1545 W Malvern Ave, Fullerton, CA 92833",
        "category": "food",
        "raw_deal_text": (
            "Military Monday: 10% off for active duty military and veterans on Mondays "
            "with valid military ID. Dine-in only."
        ),
        "discount_tags": ["military", "promotion"],
        "website": "https://redrobin.com",
    },
    {
        "name": "Boston Market",
        "address": "2408 Yorba Linda Blvd, Fullerton, CA 92831",
        "category": "food",
        "raw_deal_text": (
            "20% discount on all items for military with valid military ID, "
            "available at participating locations every day."
        ),
        "discount_tags": ["military"],
        "website": "https://bostonmarket.com",
    },
    {
        "name": "Norms Restaurant",
        "address": "1400 W Commonwealth Ave, Fullerton, CA 92833",
        "category": "food",
        "raw_deal_text": (
            "Senior menu available all day for guests 55 and older with discounted prices. "
            "Military discount: 10% off for active duty and veterans with valid ID."
        ),
        "discount_tags": ["military", "senior"],
        "website": "https://normsrestaurants.com",
    },
    {
        "name": "IHOP",
        "address": "100 W Commonwealth Ave, Fullerton, CA 92832",
        "category": "food",
        "raw_deal_text": (
            "Senior discount: 10% off for guests 55 and older at participating locations. "
            "Must ask server before ordering. Valid any day."
        ),
        "discount_tags": ["senior"],
        "website": "https://ihop.com",
    },
    {
        "name": "Black Bear Diner",
        "address": "2250 W Orangethorpe Ave, Fullerton, CA 92833",
        "category": "food",
        "raw_deal_text": (
            "Senior discount: 10% off for guests 60 and older any day. "
            "Military discount: 10% off for active duty and veterans with valid military ID."
        ),
        "discount_tags": ["military", "senior"],
        "website": "https://blackbeardiner.com",
    },
 
    # ══════════════════════════════════════════════════════════════
    # FOOD — CSUF CAMPUS DINING (Titan Tuesdays, verified source)
    # Source: fullerton.edu/food/titan-deals
    # ══════════════════════════════════════════════════════════════
 
    {
        "name": "Panda Express (CSUF Campus)",
        "address": "800 N State College Blvd – Titan Student Union, Fullerton, CA 92831",
        "category": "food",
        "raw_deal_text": (
            "Titan Tuesdays: 10% discount to anyone wearing CSUF apparel on Tuesdays. "
            "No ID required — just wear Titan gear. On-campus location only."
        ),
        "discount_tags": ["csuf", "promotion"],
        "website": "https://www.fullerton.edu/food/titan-deals/",
    },
    {
        "name": "Baja Fresh Express (CSUF Campus)",
        "address": "800 N State College Blvd – Titan Student Union, Fullerton, CA 92831",
        "category": "food",
        "raw_deal_text": (
            "Titan Tuesdays: 10% discount with CSUF apparel on Tuesdays. "
            "TitanCard holders receive sales tax exemption on meals. On-campus only."
        ),
        "discount_tags": ["csuf", "promotion"],
        "website": "https://www.fullerton.edu/food/titan-deals/",
    },
    {
        "name": "Carl's Jr. (CSUF Campus)",
        "address": "800 N State College Blvd – Titan Student Union, Fullerton, CA 92831",
        "category": "food",
        "raw_deal_text": (
            "Titan Tuesdays: 10% discount with CSUF apparel on Tuesdays. "
            "TitanCard sales tax exemption on food. On-campus location only."
        ),
        "discount_tags": ["csuf", "promotion"],
        "website": "https://www.fullerton.edu/food/titan-deals/",
    },
    {
        "name": "TOGO'S (CSUF Campus)",
        "address": "800 N State College Blvd – Titan Student Union, Fullerton, CA 92831",
        "category": "food",
        "raw_deal_text": (
            "Titan Tuesdays: 10% discount with CSUF apparel. "
            "Free regular fountain drink with any signature wrap on Tuesdays "
            "and daily via Grubhub. On-campus only."
        ),
        "discount_tags": ["csuf", "promotion"],
        "website": "https://www.fullerton.edu/food/titan-deals/",
    },
    {
        "name": "Starbucks (CSUF – Pollak Library)",
        "address": "800 N State College Blvd – Pollak Library, Fullerton, CA 92831",
        "category": "food",
        "raw_deal_text": (
            "Titan Tuesdays: 10% discount with CSUF apparel on Tuesdays. "
            "TitanCard sales tax exemption on food. On-campus only."
        ),
        "discount_tags": ["csuf", "promotion"],
        "website": "https://www.fullerton.edu/food/titan-deals/",
    },
 
    # ══════════════════════════════════════════════════════════════
    # FOOD — FULLERTON COLLEGE CAMPUS
    # Source: fullcoll.edu/students/meals
    # ══════════════════════════════════════════════════════════════
 
    {
        "name": "Fullerton College Cafeteria",
        "address": "321 E Chapman Ave – Cruz Reynoso Hall, Fullerton, CA 92832",
        "category": "food",
        "raw_deal_text": (
            "FREE meal deal every day Monday through Friday for Fullerton College students. "
            "Scan your student ID at the register to receive one meal deal of the day "
            "plus a bottled water. Vegetarian option provided daily. EBT accepted."
        ),
        "discount_tags": ["fullerton_college"],
        "website": "https://www.fullcoll.edu/students/meals/",
    },
 
    # ══════════════════════════════════════════════════════════════
    # SHOPPING — VERIFIED LOCAL + NATIONAL CHAIN DEALS
    # ══════════════════════════════════════════════════════════════
 
    {
        "name": "Best Buy (Orangefair Mall)",
        "address": "123 Orangefair Mall, Fullerton, CA 92832",
        "category": "shopping",
        "raw_deal_text": (
            "Apple Education pricing available in-store on Apple products for students "
            "with valid student ID. Savings on MacBooks, iPads, and accessories. "
            "Ask an associate at the Apple section."
        ),
        "discount_tags": ["csuf", "fullerton_college", "general_student"],
        "website": "https://bestbuy.com",
    },
    {
        "name": "AMC Theatres Fullerton 20",
        "address": "1001 S Lemon St, Fullerton, CA 92832",
        "category": "shopping",
        "raw_deal_text": (
            "Discounted movie tickets available after 4 PM daily with valid student ID. "
            "Military and veterans may also receive discounted admission — ask at the box office."
        ),
        "discount_tags": ["general_student", "csuf", "fullerton_college", "military"],
        "website": "https://amctheatres.com",
    },
    {
        "name": "Guardian Self Storage",
        "address": "2150 E Orangethorpe Ave, Fullerton, CA 92831",
        "category": "shopping",
        "raw_deal_text": (
            "10% off storage units with valid student ID. "
            "Great for students moving between dorms or apartments."
        ),
        "discount_tags": ["csuf", "fullerton_college", "general_student"],
        "website": "https://guardianselfstorage.com",
    },
    {
        "name": "Freeman Yoga",
        "address": "229 E Commonwealth Ave, Fullerton, CA 92832",
        "category": "shopping",
        "raw_deal_text": (
            "$30 for 2 weeks of unlimited intro yoga classes with valid student ID. "
            "Regular price is significantly higher. Great intro deal for students."
        ),
        "discount_tags": ["csuf", "fullerton_college", "general_student"],
        "website": "https://freemanstudios.com",
    },
    {
        "name": "Stages Theater",
        "address": "400 E Commonwealth Ave, Fullerton, CA 92832",
        "category": "shopping",
        "raw_deal_text": (
            "$2 off tickets with valid student ID. "
            "Live theater productions in downtown Fullerton."
        ),
        "discount_tags": ["csuf", "fullerton_college", "general_student"],
        "website": "https://stagestheatre.org",
    },
    {
        "name": "Titan Shops (CSUF)",
        "address": "800 N State College Blvd – Bookstore, Fullerton, CA 92831",
        "category": "shopping",
        "raw_deal_text": (
            "CSUF students save on textbook rentals and digital textbooks. "
            "Largest selection of CSUF apparel and gifts. "
            "Apple Education pricing available through TitanTech. "
            "Technology Payment Plan: up to $1,500 in tech with 12-month interest-free installments."
        ),
        "discount_tags": ["csuf"],
        "website": "https://www.titanshops.com",
    },
    {
        "name": "Target (Fullerton – Harbor Blvd)",
        "address": "1110 S Harbor Blvd, Fullerton, CA 92832",
        "category": "shopping",
        "raw_deal_text": (
            "Target Circle loyalty program offers weekly deals and 1% earnings on purchases. "
            "Military families: select merchandise available tax-free through NEXCOM partnership. "
            "Student deal: free 2-day shipping and exclusive discounts via Target Circle for College."
        ),
        "discount_tags": ["general_student", "csuf", "fullerton_college", "military"],
        "website": "https://target.com",
    },
    {
        "name": "Walmart (Fullerton – Harbor Blvd)",
        "address": "945 S Harbor Blvd, Fullerton, CA 92832",
        "category": "shopping",
        "raw_deal_text": (
            "Military discount: select merchandise tax-free for military members "
            "through AAFES and special pricing on major appliances online. "
            "Walmart+ membership available with student discount."
        ),
        "discount_tags": ["military"],
        "website": "https://walmart.com",
    },
    {
        "name": "Jo-Ann Fabrics and Crafts",
        "address": "750 S Harbor Blvd, Fullerton, CA 92832",
        "category": "shopping",
        "raw_deal_text": (
            "Senior discount: 20% off entire purchase every Tuesday for guests 55 and older. "
            "Military discount: 15% off entire purchase every day with valid military ID."
        ),
        "discount_tags": ["military", "senior"],
        "website": "https://joann.com",
    },
    {
        "name": "Michaels Arts & Crafts",
        "address": "1401 S Harbor Blvd, Fullerton, CA 92832",
        "category": "shopping",
        "raw_deal_text": (
            "Senior discount: 10% off entire purchase for guests 60 and older, "
            "available every day. Military discount: 15% off with valid military ID. "
            "Student discount: 15% off with valid student ID."
        ),
        "discount_tags": ["military", "senior", "csuf", "fullerton_college", "general_student"],
        "website": "https://michaels.com",
    },
    {
        "name": "Verizon (Fullerton – Harbor Blvd)",
        "address": "1200 S Harbor Blvd, Fullerton, CA 92832",
        "category": "shopping",
        "raw_deal_text": (
            "Military discount: up to 25% off monthly phone plans for active duty, "
            "veterans, and their families with valid military ID or verification. "
            "Student discount available on select plans — ask in store."
        ),
        "discount_tags": ["military", "general_student", "csuf", "fullerton_college"],
        "website": "https://verizon.com",
    },
    {
        "name": "T-Mobile (Fullerton – Commonwealth)",
        "address": "520 W Commonwealth Ave, Fullerton, CA 92832",
        "category": "shopping",
        "raw_deal_text": (
            "Military discount: up to 50% off family plans for active duty, veterans, "
            "Gold Star families and first responders. Verify via T-Mobile's website. "
            "Student plan discounts also available."
        ),
        "discount_tags": ["military", "general_student"],
        "website": "https://t-mobile.com",
    },
    {
        "name": "AT&T (Fullerton – Harbor Blvd)",
        "address": "800 S Harbor Blvd, Fullerton, CA 92832",
        "category": "shopping",
        "raw_deal_text": (
            "Military discount: 25% off eligible plans for active duty, veterans, "
            "National Guard, Reserves, and their families. Verification required. "
            "FirstNet available for first responders."
        ),
        "discount_tags": ["military"],
        "website": "https://att.com",
    },
    {
        "name": "Apple Store (South Coast Plaza – nearby)",
        "address": "3333 Bristol St, Costa Mesa, CA 92626",
        "category": "shopping",
        "raw_deal_text": (
            "Apple Education pricing for students and educators: save on MacBooks, "
            "iPads, and accessories. Verify with .edu email or student ID. "
            "Available in-store and online at apple.com/education."
        ),
        "discount_tags": ["csuf", "fullerton_college", "general_student"],
        "website": "https://apple.com/education",
    },
    {
        "name": "Goodwill (Fullerton – Harbor Blvd)",
        "address": "700 S Harbor Blvd, Fullerton, CA 92832",
        "category": "shopping",
        "raw_deal_text": (
            "Senior discount: 25% off entire purchase every Tuesday for guests 55 and older. "
            "Military members receive 10% off with valid military ID any day. "
            "Tag color sales rotate weekly for additional savings."
        ),
        "discount_tags": ["military", "senior"],
        "website": "https://goodwill.org",
    },
    {
        "name": "Bed Bath & Beyond / Burlington",
        "address": "1440 S Harbor Blvd, Fullerton, CA 92832",
        "category": "shopping",
        "raw_deal_text": (
            "Burlington: military members and veterans receive 10% off with valid "
            "military ID at participating locations."
        ),
        "discount_tags": ["military"],
        "website": "https://burlington.com",
    },
    {
        "name": "Old Navy (Fullerton – Orangefair Mall)",
        "address": "123 Orangefair Mall, Fullerton, CA 92832",
        "category": "shopping",
        "raw_deal_text": (
            "Military discount: 10% off for active duty, veterans, and military "
            "family members with valid ID. Available every day."
        ),
        "discount_tags": ["military"],
        "website": "https://oldnavy.gap.com",
    },
    {
        "name": "Gap (Fullerton – Orangefair Mall)",
        "address": "123 Orangefair Mall, Fullerton, CA 92832",
        "category": "shopping",
        "raw_deal_text": (
            "Military discount: 10% off for active duty, veterans, and military "
            "families with valid military ID. Available at participating locations."
        ),
        "discount_tags": ["military"],
        "website": "https://gap.com",
    },
    {
        "name": "Banana Republic (Orangefair Mall)",
        "address": "123 Orangefair Mall, Fullerton, CA 92832",
        "category": "shopping",
        "raw_deal_text": (
            "Military discount: 10% off for active duty, veterans, and their families "
            "with valid military ID, available every day."
        ),
        "discount_tags": ["military"],
        "website": "https://bananarepublic.gap.com",
    },
    {
        "name": "Levi's (Orangefair Mall)",
        "address": "123 Orangefair Mall, Fullerton, CA 92832",
        "category": "shopping",
        "raw_deal_text": (
            "Military discount: 10% off for active duty military and veterans with valid ID. "
            "Student discount: 10% off with valid student email or ID via UNiDAYS."
        ),
        "discount_tags": ["military", "general_student", "csuf", "fullerton_college"],
        "website": "https://levi.com",
    },
    {
        "name": "Sunglass Hut (Orangefair Mall)",
        "address": "123 Orangefair Mall, Fullerton, CA 92832",
        "category": "shopping",
        "raw_deal_text": (
            "Military discount: 30% off for active duty military and veterans "
            "with valid military ID at participating locations."
        ),
        "discount_tags": ["military"],
        "website": "https://sunglasshut.com",
    },
    {
        "name": "DSW Shoes (Fullerton)",
        "address": "1440 S Harbor Blvd, Fullerton, CA 92832",
        "category": "shopping",
        "raw_deal_text": (
            "Senior discount: 15% off on Tuesdays for VIP rewards members 65 and older. "
            "Military discount: 10% off with valid military ID at participating locations."
        ),
        "discount_tags": ["military", "senior"],
        "website": "https://dsw.com",
    },
    {
        "name": "Ross Dress for Less (Fullerton)",
        "address": "1120 S Harbor Blvd, Fullerton, CA 92832",
        "category": "shopping",
        "raw_deal_text": (
            "Senior discount: 10% off Tuesdays for guests 55 and older "
            "at participating locations. No loyalty card required."
        ),
        "discount_tags": ["senior"],
        "website": "https://rossstores.com",
    },
    {
        "name": "Kohl's (Fullerton)",
        "address": "2100 E Imperial Hwy, Fullerton, CA 92835",
        "category": "shopping",
        "raw_deal_text": (
            "Military discount: 15% off every Monday for active duty, veterans, and "
            "military families with valid ID. "
            "Senior discount available through Kohl's rewards program."
        ),
        "discount_tags": ["military", "senior"],
        "website": "https://kohls.com",
    },
    {
        "name": "JCPenney (Brea Mall – nearby)",
        "address": "1065 Brea Mall, Brea, CA 92821",
        "category": "shopping",
        "raw_deal_text": (
            "Military discount: 15% off for active duty, veterans, and their spouses "
            "with valid military ID, available every day. "
            "Senior discount: 15% off on Tuesdays for guests 60 and older."
        ),
        "discount_tags": ["military", "senior"],
        "website": "https://jcpenney.com",
    },
    {
        "name": "Firestone Complete Auto Care (Fullerton)",
        "address": "1530 W Commonwealth Ave, Fullerton, CA 92833",
        "category": "shopping",
        "raw_deal_text": (
            "Military discount: 10% off services for active duty and veterans with valid ID. "
            "Senior discount: 10% off for guests 60 and older. "
            "Check website for current tire and service coupons."
        ),
        "discount_tags": ["military", "senior"],
        "website": "https://firestonecompleteautocare.com",
    },
    {
        "name": "Jiffy Lube (Fullerton – Commonwealth)",
        "address": "402 W Commonwealth Ave, Fullerton, CA 92832",
        "category": "shopping",
        "raw_deal_text": (
            "Military discount: 10% off oil changes and services for active duty "
            "and veterans with valid military ID. "
            "Coupons available on website for additional savings."
        ),
        "discount_tags": ["military"],
        "website": "https://jiffylube.com",
    },
    {
        "name": "Sport Clips (Fullerton)",
        "address": "1424 W Commonwealth Ave, Fullerton, CA 92833",
        "category": "shopping",
        "raw_deal_text": (
            "Military discount: free haircut on Veterans Day and discounted cuts "
            "year-round for military members with valid ID at participating locations."
        ),
        "discount_tags": ["military"],
        "website": "https://sportclips.com",
    },
    {
        "name": "Great Clips (Fullerton – State College)",
        "address": "1640 N State College Blvd, Fullerton, CA 92831",
        "category": "shopping",
        "raw_deal_text": (
            "Military discount: free haircut on Veterans Day. "
            "Senior discount: discounted cuts available — ask in store. "
            "Check app for current coupons."
        ),
        "discount_tags": ["military", "senior"],
        "website": "https://greatclips.com",
    },
    {
        "name": "CVS Pharmacy (Fullerton – Commonwealth)",
        "address": "600 W Commonwealth Ave, Fullerton, CA 92832",
        "category": "shopping",
        "raw_deal_text": (
            "ExtraCare members 65+ receive a 20% discount on CVS Health brand products "
            "and select OTC items. Must enroll in CarePass or ExtraCare program."
        ),
        "discount_tags": ["senior"],
        "website": "https://cvs.com",
    },
    {
        "name": "Walgreens (Fullerton – Harbor Blvd)",
        "address": "500 S Harbor Blvd, Fullerton, CA 92832",
        "category": "shopping",
        "raw_deal_text": (
            "Senior discount: AARP members receive 20% off regular-priced Walgreens "
            "brand products. Military discount: 20% off for active duty and veterans "
            "on select purchases. Must have Balance Rewards account."
        ),
        "discount_tags": ["military", "senior", "aaa"],
        "website": "https://walgreens.com",
    },
]
