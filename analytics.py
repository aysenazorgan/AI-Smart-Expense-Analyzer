def monthly_summary(data):
    """Calculate monthly spending statistics."""

    return data.groupby("month").agg(
        total_spending=("amount", "sum"),
        average_expense=("amount", "mean"),
        highest_expense=("amount", "max"),
        transaction_count=("amount", "count")
    ).reset_index()


def category_summary(data):
    """Calculate total spending by category."""

    summary = data.groupby("category")["amount"].sum()
    summary = summary.sort_values(ascending=False)

    return summary.reset_index(name="total_spending")


def spending_overview(data):
    """Generate overall spending statistics."""

    if data.empty:
        return {
            "total_spending": 0,
            "average_expense": 0,
            "highest_expense": 0,
            "transaction_count": 0
        }

    return {
        "total_spending": float(data["amount"].sum()),
        "average_expense": float(data["amount"].mean()),
        "highest_expense": float(data["amount"].max()),
        "transaction_count": len(data)
    }


def monthly_growth(data):
    """Calculate month-over-month spending changes."""

    summary = monthly_summary(data)

    summary["growth_percent"] = (
        summary["total_spending"].pct_change() * 100
    )

    return summary
