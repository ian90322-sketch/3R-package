"""Integration tests for the SECOM command-line interface."""

import json
from pathlib import Path

import pytest
from click.testing import CliRunner

from three_r_package.scripts.three_r_package_script import (
    three_r_package_cli,
)


def test_secom_cli(tmp_path):
    """Check analysis from a valid CSV file."""
    csv_file = tmp_path / "sample.csv"
    csv_file.write_text(
        "Time,Pass/Fail,0\n" "2008-07-19,-1,1\n" "2008-07-21,1,5\n",
        encoding="utf-8",
    )

    runner = CliRunner()
    result = runner.invoke(
        three_r_package_cli,
        ["--input", str(csv_file)],
    )

    assert result.exit_code == 0

    report = json.loads(result.output)

    assert report["overview"]["total"] == 2
    assert report["overview"]["yield_rate"] == 50.0
    assert len(report["weekly_trend"]) == 2
    assert report["top_features"][0]["feature"] == "0"


def test_secom_cli_invalid_csv(tmp_path):
    """Check that invalid CSV data is rejected."""
    csv_file = tmp_path / "bad.csv"
    csv_file.write_text(
        "Time,0\n2008-07-19,1\n",
        encoding="utf-8",
    )

    result = CliRunner().invoke(
        three_r_package_cli,
        ["--input", str(csv_file)],
    )

    assert result.exit_code == 2
    assert "Pass/Fail" in result.output


def test_secom_cli_missing_file():
    """Check that a nonexistent file is rejected."""
    result = CliRunner().invoke(
        three_r_package_cli,
        ["--input", "nonexistent.csv"],
    )

    assert result.exit_code == 2


def test_cli_no_arguments():
    """Check that an input option is required."""
    result = CliRunner().invoke(three_r_package_cli, [])

    assert result.exit_code == 2


def test_cli_both_arguments(tmp_path):
    """Check that the input options are mutually exclusive."""
    csv_file = tmp_path / "sample.csv"
    csv_file.write_text("", encoding="utf-8")

    result = CliRunner().invoke(
        three_r_package_cli,
        [
            "--numbers",
            "10,20",
            "--input",
            str(csv_file),
        ],
    )

    assert result.exit_code == 2


def test_secom_cli_on_committed_dataset():
    """Verify CLI analysis using the committed SECOM dataset."""
    project_root = Path(__file__).resolve().parents[2]
    csv_file = project_root / "data" / "uci-secom_corrected.csv"

    assert csv_file.is_file()

    result = CliRunner().invoke(
        three_r_package_cli,
        ["--input", str(csv_file)],
    )

    assert result.exit_code == 0, result.output

    report = json.loads(result.output)
    overview = report["overview"]

    assert overview["total"] == 1567
    assert overview["passed"] == 1463
    assert overview["failed"] == 104

    assert overview["yield_rate"] == pytest.approx(1463 / 1567 * 100)
    assert overview["defect_rate"] == pytest.approx(104 / 1567 * 100)

    assert len(report["weekly_trend"]) == 14
    assert len(report["top_features"]) == 10
    assert report["top_features"][0]["feature"] == "59"
