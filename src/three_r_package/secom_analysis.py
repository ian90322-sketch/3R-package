"""Analysis of semiconductor manufacturing quality data."""

import pandas as pd


def load_secom(source):
    """Read and validate a SECOM CSV file."""
    data = pd.read_csv(source)

    if not {"Time", "Pass/Fail"}.issubset(data.columns):
        raise ValueError("CSV must contain Time and Pass/Fail columns.")

    if data.empty:
        raise ValueError("CSV must contain at least one row.")

    features = [name for name in data.columns if name.isdigit()]

    if not features:
        raise ValueError("CSV must contain numeric feature columns.")

    data = data[["Time", "Pass/Fail", *features]].copy()

    data["Time"] = pd.to_datetime(data["Time"], errors="coerce")

    if data["Time"].isna().any():
        raise ValueError("Time contains invalid or missing dates.")

    if not data["Pass/Fail"].isin([-1, 1]).all():
        raise ValueError("Pass/Fail must contain only -1 and 1.")

    data[features] = data[features].apply(pd.to_numeric, errors="raise")

    if data[features].isin([float("inf"), float("-inf")]).any().any():
        raise ValueError("Feature values must not contain infinity.")

    return data


def calculate_yield(data):
    """Calculate overall pass and fail statistics."""
    total = len(data)
    passed = int(data["Pass/Fail"].eq(-1).sum())
    failed = int(data["Pass/Fail"].eq(1).sum())

    return {
        "total": total,
        "passed": passed,
        "failed": failed,
        "yield_rate": passed / total * 100,
        "defect_rate": failed / total * 100,
    }


def weekly_defect_rate(data):
    """Calculate the defect rate for each Monday-starting week."""
    week = data["Time"].dt.to_period("W-SUN").dt.start_time
    failed = data["Pass/Fail"].eq(1)

    weekly = failed.groupby(week).agg(
        total="size",
        failed="sum",
    )

    weekly["defect_rate"] = weekly["failed"] / weekly["total"] * 100

    weekly.index = weekly.index.strftime("%Y-%m-%d")

    return weekly.rename_axis("week").reset_index().to_dict("records")


def rank_features(data, top_k=10):
    """Rank features by absolute mean difference over overall sample SD."""
    features = data.drop(columns=["Time", "Pass/Fail"])

    passed = features.loc[data["Pass/Fail"].eq(-1)]
    failed = features.loc[data["Pass/Fail"].eq(1)]

    if passed.empty or failed.empty:
        return []

    std = features.std()

    eligible = (
        (std > 0) & (passed.notna().mean() >= 0.9) & (failed.notna().mean() >= 0.9)
    )

    scores = (failed.mean() - passed.mean()).abs() / std

    ranked = (
        scores[eligible]
        .dropna()
        .sort_values(
            ascending=False,
            kind="stable",
        )
    )

    return [
        {"feature": name, "score": float(score)}
        for name, score in ranked.head(top_k).items()
    ]


def check_data_quality(data):
    """Summarize missing values, constant features and duplicate rows."""
    features = data.drop(columns=["Time", "Pass/Fail"])

    missing = int(features.isna().sum().sum())

    return {
        "feature_count": features.shape[1],
        "missing_values": missing,
        "missing_rate": missing / features.size * 100,
        "constant_features": int(features.nunique().le(1).sum()),
        "duplicate_rows": int(data.duplicated().sum()),
    }


def _json_value(value):
    """Convert validated values to JSON-compatible values."""
    if pd.isna(value):
        return None

    if isinstance(value, pd.Timestamp):
        return value.isoformat()

    return value


def export_cleaned_records(data):
    """Preserve validated values, column types and ordering."""
    return {
        "columns": list(data.columns),
        "dtypes": [str(dtype) for dtype in data.dtypes],
        "rows": [
            [_json_value(value) for value in row]
            for row in data.itertuples(index=False, name=None)
        ],
    }


def analyze_secom(source, *, include_cleaned_records=False):
    """Run all SECOM analyses and optionally include cleaned records."""
    data = load_secom(source)

    report = {
        "overview": calculate_yield(data),
        "weekly_trend": weekly_defect_rate(data),
        "top_features": rank_features(data),
        "data_quality": check_data_quality(data),
    }

    if include_cleaned_records:
        report["cleaned_records"] = export_cleaned_records(data)

    return report
