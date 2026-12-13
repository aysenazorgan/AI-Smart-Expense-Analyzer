import pandas as pd


def load_expenses(file):
    """Load expense data from a CSV file."""
    return pd.read_csv(file)


def clean_expenses(data):
    """Clean and validate expense records."""

    df = data.copy()

    required_columns = ["date", "description", "amount"]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(f"Missing column: {column}")

    df["date"] = pd.to_datetime(
        df["date"], errors="coerce"
    )

    df["amount"] = pd.to_numeric(
        df["amount"], errors="coerce"
    )

    df = df.dropna(subset=required_columns)

    df["description"] = df["description"].astype(str).str.strip()

    df = df[df["description"] != ""]
    df = df[df["amount"] > 0]

    if "category" not in df.columns:
        df["category"] = "Uncategorized"

    df["category"] = df["category"].fillna("Uncategorized")
    df["month"] = df["date"].dt.strftime("%Y-%m")

    return df.sort_values("date").reset_index(drop=True)
