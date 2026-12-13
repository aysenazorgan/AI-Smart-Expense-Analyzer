# AI Smart Expense Analyzer

An educational Python dashboard for exploring expense records, categorizing transactions, comparing monthly spending against a budget, and flagging unusual amounts using unsupervised machine learning.

## Features

- CSV upload and synthetic sample data
- Data validation and keyword-based expense categorization
- Isolation Forest anomaly detection on log-transformed transaction amounts
- Monthly and category-level spending summaries
- Budget comparisons and rule-based spending suggestions
- Interactive Plotly charts in a Streamlit dashboard

## Getting started

Use Python 3.10 or later. Open a terminal in the repository directory:

```bash
python -m venv .venv
```

Activate the virtual environment (`.venv\Scripts\activate` on Windows Command Prompt or `source .venv/bin/activate` on macOS/Linux), then run:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

The dashboard opens in your browser. Try the included sample dataset or upload a CSV and set a monthly budget.

## CSV format

```csv
date,description,amount,category
2026-10-01,Apartment rent,800,Housing
2026-10-02,Supermarket,45.50,Groceries
2026-10-03,Bus ticket,2.50,
```

`date`, `description` and `amount` are required; `category` is optional. Amounts are assumed to be positive, finite expenses in EUR. The current cleaning code drops missing and nonpositive amounts; inputs should not contain infinity. Blank categories are inferred using English keywords. Refunds, income, and currency conversion are outside the scope of this prototype.

## Project structure

| File | Purpose |
| --- | --- |
| `expenses.csv` | Synthetic sample transactions |
| `data_processor.py` | CSV loading and cleaning |
| `categorizer.py` | Keyword-based categorization |
| `anomaly_detector.py` | Isolation Forest model |
| `analytics.py` | Spending statistics |
| `budget_analyzer.py` | Budget checks and rule-based suggestions |
| `visualizations.py` | Plotly charts |
| `app.py` | Streamlit dashboard |
| `test_expense_analyzer.py` | Automated tests |
| `requirements.txt` | Python dependencies |

## Running tests

```bash
python -m pytest -q
```

## Limitations

The model considers transaction amounts only and requires at least 10 records. The default contamination setting is 10%; unusual transactions are relative to the uploaded dataset, not evidence of fraud or overspending. Categorization and budget suggestions are rule-based rather than learned. Monthly comparisons assume the available records represent the intended reporting periods; missing months are not imputed. The sample dataset is synthetic and does not establish real-world model performance. Do not upload sensitive financial data to a public or untrusted deployment. This educational tool is not financial advice.

## License

MIT (see `LICENSE`).
