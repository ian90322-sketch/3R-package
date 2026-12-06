"""Unit tests for declared SECOM agreement rules."""

from copy import deepcopy

import pytest

from three_r_package.agreement import compare_reports


@pytest.fixture
def report():
    """Return a representative SECOM report."""
    return {
        "overview": {
            "total": 100,
            "passed": 90,
            "failed": 10,
            "yield_rate": 90.0,
            "defect_rate": 10.0,
        },
        "weekly_trend": [
            {
                "week": "2008-07-14",
                "total": 100,
                "failed": 10,
                "defect_rate": 10.0,
            }
        ],
        "top_features": [
            {"feature": "59", "score": 0.62},
            {"feature": "103", "score": 0.60},
        ],
        "data_quality": {
            "feature_count": 590,
            "missing_values": 100,
            "missing_rate": 0.5,
            "constant_features": 10,
            "duplicate_rows": 0,
        },
    }


def test_identical_reports(report):
    """Identical reports must agree."""
    assert compare_reports(report, deepcopy(report)) == []


@pytest.mark.parametrize(
    "path",
    [
        ("overview", "yield_rate"),
        ("overview", "defect_rate"),
        ("weekly_trend", 0, "defect_rate"),
        ("top_features", 0, "score"),
        ("data_quality", "missing_rate"),
    ],
)
@pytest.mark.parametrize(
    "error, should_pass",
    [
        (5e-10, True),
        (1e-5, False),
    ],
)
def test_declared_tolerance(report, path, error, should_pass):
    """Only declared derived decimals receive tolerance."""
    candidate = deepcopy(report)
    target = candidate

    for part in path[:-1]:
        target = target[part]

    target[path[-1]] += error

    differences = compare_reports(report, candidate)

    assert (differences == []) == should_pass


@pytest.mark.parametrize(
    "actual, should_pass",
    [
        (0.0, True),
        (1e-9, True),
        (1.01e-9, False),
    ],
)
def test_absolute_tolerance(actual, should_pass):
    """Check the absolute tolerance near zero."""
    expected = {"overview": {"yield_rate": 0.0}}
    candidate = {"overview": {"yield_rate": actual}}

    differences = compare_reports(expected, candidate)

    assert (differences == []) == should_pass


@pytest.mark.parametrize(
    "actual, should_pass",
    [
        (100.00000005, True),
        (100.0000002, False),
    ],
)
def test_relative_tolerance(actual, should_pass):
    """Check the relative tolerance for larger decimals."""
    expected = {"overview": {"yield_rate": 100.0}}
    candidate = {"overview": {"yield_rate": actual}}

    differences = compare_reports(expected, candidate)

    assert (differences == []) == should_pass


def test_count_mismatch(report):
    """Counts must match exactly."""
    candidate = deepcopy(report)
    candidate["overview"]["total"] += 1

    differences = compare_reports(report, candidate)

    assert differences
    assert "$.overview.total" in differences[0]


def test_date_mismatch(report):
    """Dates must match exactly."""
    candidate = deepcopy(report)
    candidate["weekly_trend"][0]["week"] = "2008-07-21"

    assert compare_reports(report, candidate)


def test_feature_order_mismatch(report):
    """Feature ranking order must remain unchanged."""
    candidate = deepcopy(report)
    candidate["top_features"].reverse()

    assert compare_reports(report, candidate)


def test_missing_field(report):
    """Missing JSON fields must be detected."""
    candidate = deepcopy(report)
    del candidate["overview"]["failed"]

    assert compare_reports(report, candidate)


def test_extra_field(report):
    """Unexpected JSON fields must be detected."""
    candidate = deepcopy(report)
    candidate["overview"]["extra"] = 1

    assert compare_reports(report, candidate)


def test_list_length_mismatch(report):
    """Array lengths must match."""
    candidate = deepcopy(report)
    candidate["top_features"].pop()

    assert compare_reports(report, candidate)


def test_key_order_mismatch():
    """JSON object field order must remain unchanged."""
    expected = {"first": 1, "second": 2}
    candidate = {"second": 2, "first": 1}

    assert compare_reports(expected, candidate)


@pytest.mark.parametrize(
    "expected, actual",
    [
        (100, 100.0),
        (True, 1),
        (None, 0),
        (None, 0.0),
        ("59", 59),
        ([], {}),
    ],
)
def test_type_mismatch(expected, actual):
    """Different JSON value types must not agree."""
    assert compare_reports(
        {"value": expected},
        {"value": actual},
    )


def test_matching_null_values():
    """Matching null values must agree."""
    assert (
        compare_reports(
            {"value": None},
            {"value": None},
        )
        == []
    )


def test_undeclared_float_must_be_exact():
    """Undeclared decimal fields receive no tolerance."""
    expected = {"value": 1.0}
    candidate = {"value": 1.0000000001}

    assert compare_reports(expected, candidate)


@pytest.mark.parametrize(
    "value",
    [
        float("nan"),
        float("inf"),
        float("-inf"),
    ],
)
def test_non_finite_values(value):
    """Non-finite decimal values must be rejected."""
    report = {"overview": {"yield_rate": value}}

    assert compare_reports(report, report)
