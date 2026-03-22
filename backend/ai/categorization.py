import spacy

try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    nlp = None

KEYWORDS_MAP = {
    "food": ["food", "grocery", "restaurant", "meal", "snack", "coffee", "lunch", "dinner", "breakfast", "burger", "pizza"],
    "transport": ["transport", "bus", "train", "uber", "lyft", "taxi", "gas", "fuel", "car", "subway", "flight"],
    "entertainment": ["movie", "cinema", "game", "concert", "netflix", "spotify", "subscription", "party", "club"],
    "education": ["book", "course", "tuition", "school", "college", "notebook", "pen", "udemy", "class"],
    "shopping": ["clothes", "shoes", "shirt", "pant", "amazon", "mall", "electronics", "phone"],
    "housing": ["rent", "lease", "electricity", "water", "utility", "internet", "wifi"],
    "health": ["doctor", "medicine", "pharmacy", "clinic", "hospital", "gym", "fitness"]
}

def categorize_expense(title: str) -> str:
    title_lower = title.lower()

    if nlp:
        doc = nlp(title_lower)
        tokens = [token.lemma_ for token in doc if not token.is_stop and not token.is_punct]
    else:
        tokens = title_lower.split()

    best_category = "Other"
    max_matches = 0

    for category, keywords in KEYWORDS_MAP.items():
        matches = sum(1 for token in tokens if token in keywords)
        
        # Check sub-strings if no exact matches (basic fallback)
        if matches == 0:
            matches = sum(1 for word in keywords if word in title_lower)

        if matches > max_matches:
            max_matches = matches
            best_category = category

    return best_category.capitalize()
