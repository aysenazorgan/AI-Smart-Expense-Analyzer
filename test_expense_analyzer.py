from io import StringIO

import numpy as np
import pandas as pd
import pytest

from data_processor import load_expenses, clean_expenses
from categorizer import categorize_expense, categorize_expenses
from anomaly_detector import detect_anomalies, get_unusual_expenses
from analytics import monthly_summary, category_summary, spending_overview, monthly_growth
from budget_analyzer import analyze_budget, generate_recommendations
from visualizations import monthly_chart, category_chart, anomaly_chart, budget_chart


@pytest.fixture
def expenses():
    csv = StringIO(
        'date,description,amount,category\n'
        '2026-10-01,Supermarket,40,\n'
        '2026-10-02,Bus ticket,10,Transport\n'
        '2026-11-01,Restaurant,25,\n'
        '2026-11-02,Books,75,Education\n'
    )
    return categorize_expenses(clean_expenses(load_expenses(csv)))


def test_cleaning_invalid_records():
    raw = pd.DataFrame({
        'date': ['2026-10-01', 'bad', '2026-10-02', '2026-10-03'],
        'description': [' Coffee ', 'Bus', 'Refund', ''],
        'amount': [4, 5, -2, 1],
    })
    data = clean_expenses(raw)
    assert len(data) == 1
    assert data.iloc[0]['description'] == 'Coffee'
    assert data.iloc[0]['month'] == '2026-10'


def test_missing_required_column():
    with pytest.raises(ValueError, match='Missing column'):
        clean_expenses(pd.DataFrame({'date': []}))


def test_categorization(expenses):
    assert categorize_expense('Train ticket') == 'Transport'
    assert categorize_expense('Unknown merchant') == 'Other'
    assert expenses['category'].tolist() == ['Groceries', 'Transport', 'Food', 'Education']


def test_monthly_and_category_analytics(expenses):
    assert monthly_summary(expenses)['total_spending'].tolist() == [50, 100]
    assert category_summary(expenses)['total_spending'].sum() == 150
    assert spending_overview(expenses)['transaction_count'] == 4
    assert monthly_growth(expenses)['growth_percent'].iloc[1] == pytest.approx(100)
    assert pd.isna(monthly_growth(expenses)['growth_percent'].iloc[0])


def test_budget_analysis(expenses):
    summary = analyze_budget(expenses, 80)
    assert summary['over_budget'].tolist() == [False, True]
    assert summary['remaining_budget'].tolist() == [30, -20]
    assert any('exceeding' in x for x in generate_recommendations(expenses, 80))
    with pytest.raises(ValueError):
        analyze_budget(expenses, 0)


def test_small_dataset_anomaly_detection(expenses):
    result = detect_anomalies(expenses)
    assert not result['is_anomaly'].any()
    assert result['anomaly_score'].isna().all()
    assert get_unusual_expenses(result).empty


def test_isolation_forest():
    data = pd.DataFrame({'amount': [10.0] * 19 + [1000.0]})
    result = detect_anomalies(data)
    assert bool(result.iloc[-1]['is_anomaly'])
    assert np.isfinite(result['anomaly_score']).all()
    assert get_unusual_expenses(result).iloc[0]['amount'] == 1000
    assert 'is_anomaly' not in data.columns


def test_visualizations(expenses):
    data = detect_anomalies(expenses)
    for figure in (monthly_chart(data), category_chart(data),
                   anomaly_chart(data), budget_chart(data, 80)):
        assert len(figure.data) > 0
