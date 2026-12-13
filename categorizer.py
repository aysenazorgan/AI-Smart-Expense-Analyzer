import re


CATEGORY_KEYWORDS = {
    "Housing": ["rent", "apartment", "mortgage"],
    "Groceries": ["supermarket", "grocery", "market"],
    "Transport": ["bus", "train", "taxi", "fuel", "metro"],
    "Food": ["restaurant", "coffee", "pizza", "cafe"],
    "Utilities": ["internet", "electricity", "mobile", "water"],
    "Shopping": ["clothing", "electronics", "shopping"],
    "Education": ["university", "books", "course", "tuition"],
    "Entertainment": ["cinema", "concert", "netflix", "music"],
    "Health": ["pharmacy", "hospital", "doctor", "medicine"]
}


def categorize_expense(description):
    """Automatically categorize an expense."""

    description = description.lower()

    for category, keywords in CATEGORY_KEYWORDS.items():
        for keyword in keywords:
            pattern = r"\b" + re.escape(keyword) + r"\b"

            if re.search(pattern, description):
                return category

    return "Other"


def categorize_expenses(data):
    """Assign categories to uncategorized expenses."""

    df = data.copy()

    if "category" not in df.columns:
        df["category"] = "Uncategorized"

    for index, row in df.iterrows():
        category = str(row["category"]).strip().lower()

        if category in ("uncategorized", "", "nan", "none"):
            df.at[index, "category"] = categorize_expense(
                row["description"]
            )

    return df
