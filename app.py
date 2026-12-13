from pathlib import Path

import streamlit as st

from data_processor import load_expenses, clean_expenses
from categorizer import categorize_expenses
from anomaly_detector import detect_anomalies, get_unusual_expenses
from analytics import spending_overview
from budget_analyzer import generate_recommendations
from visualizations import (
    monthly_chart,
    category_chart,
    anomaly_chart,
    budget_chart
)


st.set_page_config(
    page_title="AI Smart Expense Analyzer",
    page_icon="💰",
    layout="wide"
)

st.title("AI Smart Expense Analyzer")
st.write("Intelligent expense tracking and financial analytics.")

st.sidebar.header("Settings")

monthly_budget = st.sidebar.number_input(
    "Monthly Budget (€)",
    min_value=1.0,
    value=1500.0,
    step=50.0
)

uploaded_file = st.sidebar.file_uploader(
    "Upload expense CSV",
    type=["csv"]
)

try:
    if uploaded_file is not None:
        raw_data = load_expenses(uploaded_file)
    else:
        raw_data = load_expenses(
            Path(__file__).with_name("expenses.csv")
        )
        st.info("Currently displaying synthetic sample data.")

    data = clean_expenses(raw_data)
    data = categorize_expenses(data)

    if data.empty:
        st.warning("No valid expense records found.")
        st.stop()

    data = detect_anomalies(data)
    overview = spending_overview(data)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Spending",
        f"€{overview['total_spending']:,.2f}"
    )

    col2.metric(
        "Average Expense",
        f"€{overview['average_expense']:,.2f}"
    )

    col3.metric(
        "Highest Expense",
        f"€{overview['highest_expense']:,.2f}"
    )

    col4.metric(
        "Transactions",
        overview["transaction_count"]
    )

    st.divider()

    left, right = st.columns(2)

    with left:
        st.plotly_chart(monthly_chart(data))
        st.plotly_chart(anomaly_chart(data))

    with right:
        st.plotly_chart(category_chart(data))
        st.plotly_chart(
            budget_chart(data, monthly_budget)
        )

    st.subheader("AI Detected Unusual Expenses")

    if len(data) < 10:
        st.info("At least 10 records are needed for anomaly detection.")
    else:
        st.dataframe(get_unusual_expenses(data))

    st.subheader("Budget Recommendations")

    for recommendation in generate_recommendations(
        data, monthly_budget
    ):
        st.write(f"- {recommendation}")

    st.subheader("Expense Records")
    st.dataframe(data)

except Exception as error:
    st.error(f"Unable to process expenses: {error}")

st.divider()

st.caption(
    "Educational machine learning prototype. "
    "Anomaly scores do not indicate fraud. "
    "Do not upload sensitive financial information."
)
