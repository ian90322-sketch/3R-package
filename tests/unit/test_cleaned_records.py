"""Tests for cleaned record exports and exact agreement."""

from copy import deepcopy
from io import StringIO

import pandas as pd
import pytest

from three_r_package.agreement import compare_reports
from three_r_package.secom_analysis import (
    analyze_secom,
    export_cleaned_records,
    load_secom,
)


@pytest.fixture
def csv_data():
    """Provide a small CSV containing valid values and missing data."""
    return (
        "Time,Pass/Fail,0,1\n"
        "2008-07-19 11:55:00,-1,3030.93,\n"
        "2008-07-20 12:30:00,1,3095.2,2510.3\n"
    )


@pytest.fixture
def full_report(csv_data):
    """Provide a complete report for agreement tests."""
    return analyze_secom(
        StringIO(csv_data),
        include_cleaned_records=True,
    )


def test_default_report_unchanged(csv_data):
    """Default reports must retain their original structure."""
    result = analyze_secom(StringIO(csv_data))

    assert list(result) == [
        "overview",
        "weekly_trend",
        "top_features",
        "data_quality",
    ]


def test_cleaned_records_structure(full_report):
    """Preserve columns, types, dates, and values."""
    cleaned = full_report["cleaned_records"]

    assert cleaned["columns"] == ["Time", "Pass/Fail", "0", "1"]

    assert cleaned["dtypes"] == [
        "datetime64[ns]",
        "int64",
        "float64",
        "float64",
    ]

    assert cleaned["rows"] == [
        ["2008-07-19T11:55:00", -1, 3030.93, None],
        ["2008-07-20T12:30:00", 1, 3095.2, 2510.3],
    ]


def test_export_does_not_modify_dataframe(csv_data):
    """Export must not modify the validated data."""
    data = load_secom(StringIO(csv_data))
    original = data.copy(deep=True)

    export_cleaned_records(data)

    pd.testing.assert_frame_equal(data, original)


def test_analysis_results_unchanged(csv_data):
    """Including cleaned records must not change statistics."""
    expected = analyze_secom(StringIO(csv_data))

    actual = analyze_secom(
        StringIO(csv_data),
        include_cleaned_records=True,
    )

    assert actual.pop("cleaned_records")
    assert compare_reports(expected, actual) == []


def test_identical_cleaned_records(full_report):
    """Identical complete reports must agree."""
    assert compare_reports(full_report, deepcopy(full_report)) == []


@pytest.mark.parametrize(
    "path, value",
    [
        (("rows", 0, 2), 3031.93),
        (("rows", 0, 3), 0.0),
        (("rows", 0, 0), "2008-07-20T11:55:00"),
        (("rows", 0, 1), -1.0),
        (("dtypes", 2), "int64"),
        (("rows", 0, 2), 3030.9300000001),
    ],
    ids=[
        "feature-value",
        "null-versus-zero",
        "date",
        "value-type",
        "column-dtype",
        "tiny-feature-difference",
    ],
)
def test_cleaned_record_mismatch(full_report, path, value):
    """Every cleaned record difference must be rejected."""
    candidate = deepcopy(full_report)
    target = candidate["cleaned_records"]

    for part in path[:-1]:
        target = target[part]

    target[path[-1]] = value

    differences = compare_reports(full_report, candidate)

    assert differences
    assert "$.cleaned_records" in differences[0]


@pytest.mark.parametrize("field", ["rows", "columns"])
def test_cleaned_record_order(full_report, field):
    """Row and column ordering must match exactly."""
    candidate = deepcopy(full_report)
    candidate["cleaned_records"][field].reverse()

    differences = compare_reports(full_report, candidate)

    assert differences
    assert f"$.cleaned_records.{field}" in differences[0]
