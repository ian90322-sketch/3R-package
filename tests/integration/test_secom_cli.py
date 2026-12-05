"""Integration tests for the SECOM command-line interface."""

import json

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
