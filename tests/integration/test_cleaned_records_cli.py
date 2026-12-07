"""Integration tests for optional cleaned record CLI output."""

import json

import pytest
from click.testing import CliRunner

from three_r_package.scripts.three_r_package_script import (
    three_r_package_cli,
)


@pytest.fixture
def sample_csv(tmp_path):
    """Create a valid temporary SECOM CSV."""
    path = tmp_path / "sample.csv"

    path.write_text(
        "Time,Pass/Fail,0,1\n"
        "2008-07-19 11:55:00,-1,3030.93,\n"
        "2008-07-20 12:30:00,1,3095.2,2510.3\n",
        encoding="utf-8",
    )

    return path


def test_cli_default_output(sample_csv):
    """Keep cleaned records out of the default CLI report."""
    runner = CliRunner()

    result = runner.invoke(
        three_r_package_cli,
        ["--input", str(sample_csv)],
    )

    assert result.exit_code == 0

    report = json.loads(result.output)

    assert "overview" in report
    assert "cleaned_records" not in report


def test_cli_include_cleaned_records(sample_csv):
    """Return complete validated records when requested."""
    runner = CliRunner()

    result = runner.invoke(
        three_r_package_cli,
        [
            "--input",
            str(sample_csv),
            "--include-cleaned-records",
        ],
    )

    assert result.exit_code == 0

    report = json.loads(result.output)
    cleaned = report["cleaned_records"]

    assert len(cleaned["rows"]) == 2
    assert cleaned["columns"] == ["Time", "Pass/Fail", "0", "1"]
    assert cleaned["rows"][0] == [
        "2008-07-19T11:55:00",
        -1,
        3030.93,
        None,
    ]


def test_cleaned_records_requires_csv():
    """Reject cleaned records mode without CSV input."""
    runner = CliRunner()

    result = runner.invoke(
        three_r_package_cli,
        [
            "--numbers",
            "10,20,30",
            "--include-cleaned-records",
        ],
    )

    assert result.exit_code != 0
    assert "--include-cleaned-records requires --input" in result.output


def test_cli_invalid_csv_with_cleaned_records(tmp_path):
    """Reject invalid CSV even with cleaned records enabled."""
    path = tmp_path / "invalid.csv"

    path.write_text(
        "Time,0\n2008-07-19,1\n",
        encoding="utf-8",
    )

    runner = CliRunner()

    result = runner.invoke(
        three_r_package_cli,
        [
            "--input",
            str(path),
            "--include-cleaned-records",
        ],
    )

    assert result.exit_code != 0
    assert "Pass/Fail" in result.output
