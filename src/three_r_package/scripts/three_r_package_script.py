"""Command-line interface for statistics and SECOM analysis."""

import json

import click

from three_r_package.secom_analysis import analyze_secom
from three_r_package.three_r_package import describe_numbers


@click.command()
@click.option(
    "--numbers",
    help="Comma-separated numbers, e.g. 10,20,30,40,50",
)
@click.option(
    "--input",
    "input_file",
    type=click.Path(exists=True, dir_okay=False, readable=True),
    help="Path to a SECOM CSV file.",
)
@click.option(
    "--include-cleaned-records",
    is_flag=True,
    help="Include validated records and data types for agreement checks.",
)
def three_r_package_cli(numbers, input_file, include_cleaned_records):
    """Calculate descriptive statistics or analyze SECOM data."""
    if numbers is None and input_file is None:
        raise click.UsageError("Provide --numbers or --input.")

    if numbers is not None and input_file is not None:
        raise click.UsageError("Use only one of --numbers or --input.")

    if include_cleaned_records and input_file is None:
        raise click.UsageError("--include-cleaned-records requires --input.")

    if input_file is not None:
        try:
            results = analyze_secom(
                input_file,
                include_cleaned_records=include_cleaned_records,
            )
            output = json.dumps(results, indent=2, allow_nan=False)
        except (ValueError, OSError) as exc:
            raise click.BadParameter(str(exc), param_hint="--input") from exc

        click.echo(output)
        return

    try:
        values = [float(x.strip()) for x in numbers.split(",")]
        results = describe_numbers(values)
    except ValueError as exc:
        raise click.BadParameter(str(exc), param_hint="--numbers") from exc

    click.echo("Descriptive Statistics")
    click.echo("-" * 30)

    for name, value in results.items():
        if name == "Count":
            click.echo(f"{name:<20}: {value}")
        else:
            click.echo(f"{name:<20}: {value:.2f}")
