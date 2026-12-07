"""Compare SECOM reports using declared agreement rules."""

import math

ABS_TOL = 1e-9
REL_TOL = 1e-9

TOLERANCE_PATHS = {
    ("overview", "yield_rate"),
    ("overview", "defect_rate"),
    ("weekly_trend", None, "defect_rate"),
    ("top_features", None, "score"),
    ("data_quality", "missing_rate"),
}


def _location(path):
    """Return a readable JSON field location."""
    return "$" + "".join(
        f"[{part}]" if isinstance(part, int) else f".{part}" for part in path
    )


def _compare_float(expected, actual, path, differences):
    """Compare finite decimal values using the declared rule."""
    location = _location(path)

    if not math.isfinite(expected) or not math.isfinite(actual):
        differences.append(f"{location}: non-finite number")
        return

    pattern = tuple(None if isinstance(part, int) else part for part in path)

    tolerance = 0.0

    if pattern in TOLERANCE_PATHS:
        tolerance = max(ABS_TOL, REL_TOL * abs(expected))

    error = abs(actual - expected)

    if error > tolerance:
        differences.append(
            f"{location}: expected={expected}, actual={actual}, "
            f"error={error}, tolerance={tolerance}"
        )


def _compare_dict(expected, actual, path, differences):
    """Compare object fields and their ordering."""
    if list(expected) != list(actual):
        differences.append(
            f"{_location(path)}: keys or key order differ; "
            f"expected={list(expected)}, actual={list(actual)}"
        )

    for key in expected:
        if key in actual:
            _compare(
                expected[key],
                actual[key],
                (*path, key),
                differences,
            )


def _compare_list(expected, actual, path, differences):
    """Compare array lengths, ordering and contents."""
    if len(expected) != len(actual):
        differences.append(
            f"{_location(path)}: array length differs; "
            f"expected={len(expected)}, actual={len(actual)}"
        )

    for index, (left, right) in enumerate(zip(expected, actual, strict=False)):
        _compare(left, right, (*path, index), differences)


def _compare(expected, actual, path, differences):
    """Recursively compare JSON values without dropping fields."""
    location = _location(path)

    if type(expected) is not type(actual):
        differences.append(
            f"{location}: type mismatch; "
            f"expected={type(expected).__name__}, "
            f"actual={type(actual).__name__}"
        )
    elif isinstance(expected, dict):
        _compare_dict(expected, actual, path, differences)
    elif isinstance(expected, list):
        _compare_list(expected, actual, path, differences)
    elif isinstance(expected, float):
        _compare_float(expected, actual, path, differences)
    elif expected != actual:
        differences.append(f"{location}: expected={expected!r}, actual={actual!r}")


def compare_reports(expected, actual):
    """Return differences between reference and candidate reports."""
    differences = []
    _compare(expected, actual, (), differences)
    return differences
