import plotly.express as px

from analytics import monthly_summary, category_summary
from budget_analyzer import analyze_budget


def monthly_chart(data):
    """Visualize monthly spending."""

    summary = monthly_summary(data)

    return px.bar(
        summary,
        x="month",
        y="total_spending",
        title="Monthly Spending",
        labels={"total_spending": "Amount (€)"}
    )


def category_chart(data):
    """Visualize spending by category."""

    summary = category_summary(data)

    return px.pie(
        summary,
        names="category",
        values="total_spending",
        title="Expense Distribution",
        hole=0.4
    )


def anomaly_chart(data):
    """Highlight unusual expenses."""

    return px.scatter(
        data,
        x="date",
        y="amount",
        color="is_anomaly",
        hover_data=["description", "category"],
        title="AI Expense Anomaly Detection",
        color_discrete_map={
            True: "#EF553B",
            False: "#636EFA"
        }
    )


def budget_chart(data, monthly_budget):
    """Compare actual spending with monthly budget."""

    summary = analyze_budget(data, monthly_budget)

    return px.bar(
        summary,
        x="month",
        y=["total_spending", "budget"],
        barmode="group",
        title="Monthly Budget Comparison",
        labels={"value": "Amount (€)"}
    )
