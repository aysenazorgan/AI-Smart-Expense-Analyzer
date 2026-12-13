from analytics import category_summary


def analyze_budget(data, monthly_budget):
    """Compare monthly spending with the budget."""

    if monthly_budget <= 0:
        raise ValueError("Budget must be positive")

    summary = data.groupby("month")["amount"].sum()
    summary = summary.reset_index(name="total_spending")

    summary["budget"] = monthly_budget

    summary["remaining_budget"] = (
        monthly_budget - summary["total_spending"]
    )

    summary["budget_usage"] = (
        summary["total_spending"] / monthly_budget * 100
    )

    summary["over_budget"] = (
        summary["total_spending"] > monthly_budget
    )

    return summary


def generate_recommendations(data, monthly_budget):
    """Generate rule-based spending recommendations."""

    recommendations = []

    if data.empty:
        return ["No expense data available."]

    budget = analyze_budget(data, monthly_budget)

    if budget["over_budget"].any():
        recommendations.append(
            "Review expenses in months exceeding your budget."
        )

    categories = category_summary(data)

    for category in ["Shopping", "Food", "Entertainment"]:
        spending = categories.loc[
            categories["category"] == category,
            "total_spending"
        ].sum()

        if spending > 0:
            recommendations.append(
                f"Review {category.lower()} expenses "
                "for potential savings."
            )

    if not recommendations:
        recommendations.append(
            "Continue monitoring your spending regularly."
        )

    return recommendations
