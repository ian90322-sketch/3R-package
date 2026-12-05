"""Unit tests for SECOM analysis functions."""

from io import StringIO

import pytest

from three_r_package.secom_analysis import (
    analyze_secom,
    calculate_yield,
    check_data_quality,
    load_secom,
    rank_features,
    weekly_defect_rate,
)


@pytest.fixture
def sample_data():
    """Create a small manufacturing dataset for testing."""
    csv = StringIO(
        "Time,Pass/Fail,0,1,2,3\n"
        "2008-07-19,-1,1,10,1,1\n"
        "2008-07-20,-1,2,10,,2\n"
        "2008-07-21,1,5,10,3,1\n"
        "2008-07-22,1,6,10,4,2\n"
    )
    return load_secom(csv)


def test_load_secom(sample_data):
    """Check that valid CSV data can be loaded."""
    assert len(sample_data) == 4
    assert sample_data.shape[1] == 6


def test_calculate_yield(sample_data):
    """Check overall yield calculations."""
    result = calculate_yield(sample_data)

    assert result["total"] == 4
    assert result["passed"] == 2
    assert result["failed"] == 2
    assert result["yield_rate"] == 50.0
    assert result["defect_rate"] == 50.0


def test_weekly_defect_rate(sample_data):
    """Check weekly defect rates."""
    result = weekly_defect_rate(sample_data)

    assert len(result) == 2
    assert result[0]["week"] == "2008-07-14"
    assert result[0]["defect_rate"] == 0.0
    assert result[1]["week"] == "2008-07-21"
    assert result[1]["defect_rate"] == 100.0


def test_rank_features(sample_data):
    """Check feature ranking and eligibility rules."""
    result = rank_features(sample_data)

    assert result[0]["feature"] == "0"
    assert result[0]["score"] == pytest.approx(4 / (17 / 3) ** 0.5)

    assert result[1]["feature"] == "3"
    assert result[1]["score"] == 0.0
    assert len(result) == 2


def test_rank_features_top_k(sample_data):
    """Check the requested ranking size."""
    assert len(rank_features(sample_data, top_k=1)) == 1


def test_rank_features_single_class(sample_data):
    """Check ranking when only passed samples exist."""
    passed = sample_data.loc[sample_data["Pass/Fail"].eq(-1)]

    assert rank_features(passed) == []


def test_check_data_quality(sample_data):
    """Check missing values and constant features."""
    result = check_data_quality(sample_data)

    assert result["feature_count"] == 4
    assert result["missing_values"] == 1
    assert result["missing_rate"] == 6.25
    assert result["constant_features"] == 1
    assert result["duplicate_rows"] == 0


@pytest.mark.parametrize(
    "content",
    [
        "Time,0\n2008-07-19,1\n",
        "Time,Pass/Fail,0\n",
        "Time,Pass/Fail\n2008-07-19,-1\n",
        "Time,Pass/Fail,0\ninvalid,-1,1\n",
        "Time,Pass/Fail,0\n2008-07-19,2,1\n",
        "Time,Pass/Fail,0\n2008-07-19,-1,abc\n",
        "Time,Pass/Fail,0\n2008-07-19,-1,inf\n",
    ],
)
def test_invalid_csv(content):
    """Check that invalid manufacturing data is rejected."""
    with pytest.raises(ValueError):
        load_secom(StringIO(content))


def test_analyze_secom():
    """Check the combined analysis report."""
    csv = StringIO("Time,Pass/Fail,0\n" "2008-07-19,-1,1\n" "2008-07-21,1,5\n")

    result = analyze_secom(csv)

    assert result["overview"]["total"] == 2
    assert result["overview"]["yield_rate"] == 50.0
    assert len(result["weekly_trend"]) == 2
    assert result["top_features"][0]["feature"] == "0"
    assert result["data_quality"]["feature_count"] == 1
