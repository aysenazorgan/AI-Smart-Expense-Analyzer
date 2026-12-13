from sklearn.ensemble import IsolationForest
import numpy as np


def detect_anomalies(data, contamination=0.1):
    """Detect unusual expenses using Isolation Forest."""

    df = data.copy()

    if len(df) < 10:
        df["is_anomaly"] = False
        df["anomaly_score"] = np.nan
        return df

    features = np.log1p(
        df[["amount"]].to_numpy(dtype=float)
    )

    model = IsolationForest(
        n_estimators=100,
        contamination=contamination,
        random_state=42
    )

    predictions = model.fit_predict(features)

    df["is_anomaly"] = predictions == -1
    df["anomaly_score"] = -model.score_samples(features)

    return df


def get_unusual_expenses(data):
    """Return expenses flagged as unusual."""

    return data[data["is_anomaly"]].sort_values(
        "anomaly_score",
        ascending=False
    )
