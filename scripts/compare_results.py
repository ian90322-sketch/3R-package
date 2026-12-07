"""Compare JSON reports from different execution environments."""

import argparse
import json
from pathlib import Path

import click

from three_r_package.agreement import compare_reports


def reject_constant(value):
    """Reject invalid JSON numeric constants."""
    raise ValueError(f"Invalid JSON constant: {value}")


def unique_object(pairs):
    """Reject duplicate JSON object keys."""
    result = {}

    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key: {key}")

        result[key] = value

    return result


def read_report(path):
    """Read a JSON report without silently discarding fields."""
    with path.open(encoding="utf-8") as file:
        return json.load(
            file,
            parse_constant=reject_constant,
            object_pairs_hook=unique_object,
        )


def main():
    """Compare candidate reports against the first reference."""
    parser = argparse.ArgumentParser(
        description="Check agreement between SECOM analysis results."
    )

    parser.add_argument("reference", type=Path)
    parser.add_argument("candidates", nargs="+", type=Path)

    args = parser.parse_args()
    failed = False

    try:
        expected = read_report(args.reference)

        click.echo(f"Reference: {args.reference}")

        for candidate in args.candidates:
            actual = read_report(candidate)
            differences = compare_reports(expected, actual)

            click.echo(f"\nComparing: {candidate}")

            if differences:
                failed = True
                click.echo(f"FAIL: {len(differences)} difference(s)")

                for difference in differences:
                    click.echo(f"  - {difference}")
            else:
                click.echo("PASS: All fields agree.")

    except (OSError, ValueError) as error:
        parser.exit(2, f"ERROR: {error}\n")

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
