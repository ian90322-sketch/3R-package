import pytest

from three_r_package.three_r_package import describe_numbers, hello_world


@pytest.mark.parametrize(
    "test_input, expected",
    [
        ("testing", "Hello world!: testing"),
        ("123", "Hello world!: 123"),
    ],
)
def test_hello_world(test_input, expected):
    assert hello_world(test_input) == expected


def test_descriptive_statistics():
    results = describe_numbers([10, 20, 30, 40, 50])

    assert results["Count"] == 5
    assert results["Mean"] == pytest.approx(30)
    assert results["Median"] == pytest.approx(30)
    assert results["Sample Variance"] == pytest.approx(250)
    assert results["Sample Std Dev"] == pytest.approx(15.8113883)
    assert results["Minimum"] == 10
    assert results["Maximum"] == 50
    assert results["Range"] == 40


@pytest.mark.parametrize(
    "numbers, expected",
    [
        ([1, 2, 3], 2),
        ([5, 5, 5], 5),
        ([-10, 0, 10], 0),
        ([0.1, 0.2, 0.3], 0.2),
    ],
)
def test_mean(numbers, expected):
    results = describe_numbers(numbers)
    assert results["Mean"] == pytest.approx(expected)


@pytest.mark.parametrize("numbers", [[], [10]])
def test_insufficient_numbers(numbers):
    with pytest.raises(ValueError, match="At least two numbers"):
        describe_numbers(numbers)


@pytest.mark.parametrize(
    "numbers",
    [
        [1, float("inf")],
        [1, float("-inf")],
        [1, float("nan")],
    ],
)
def test_non_finite_numbers(numbers):
    with pytest.raises(ValueError, match="All numbers must be finite"):
        describe_numbers(numbers)


def test_sum():
    """Check the sum of all input numbers."""
    results = describe_numbers([10, 20, 30, 40, 50])

    assert results["Sum"] == 150
