"""Integration tests for the descriptive statistics CLI."""

import pytest
from click.testing import CliRunner

from three_r_package.scripts.three_r_package_script import three_r_package_cli


def test_cli_descriptive_statistics():
    """Check the complete CLI output."""
    runner = CliRunner()
    result = runner.invoke(
        three_r_package_cli,
        ["--numbers", "10,20,30,40,50"],
    )

    assert result.exit_code == 0
    assert "Count               : 5" in result.output
    assert "Mean                : 30.00" in result.output
    assert "Median              : 30.00" in result.output
    assert "Sample Variance     : 250.00" in result.output
    assert "Sample Std Dev      : 15.81" in result.output
    assert "Minimum             : 10.00" in result.output
    assert "Maximum             : 50.00" in result.output
    assert "Range               : 40.00" in result.output
    assert "Sum                 : 151.00" in result.output


@pytest.mark.parametrize(
    "numbers, expected",
    [
        ("10", "At least two numbers"),
        ("abc", "Invalid value"),
        ("1,inf", "All numbers must be finite"),
    ],
)
def test_cli_invalid_input(numbers, expected):
    """Check that invalid inputs produce clear errors."""
    runner = CliRunner()
    result = runner.invoke(
        three_r_package_cli,
        ["--numbers", numbers],
    )

    assert result.exit_code == 2
    assert expected in result.output


def test_cli_help():
    """Check that the CLI provides usage instructions."""
    runner = CliRunner()
    result = runner.invoke(three_r_package_cli, ["--help"])

    assert result.exit_code == 0
    assert "--numbers" in result.output
