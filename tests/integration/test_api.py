"""Integration tests for the SECOM API."""

import pytest
from fastapi.testclient import TestClient

from three_r_package.api import app

client = TestClient(app)

VALID_CSV = (
    "Time,Pass/Fail,0,1\n"
    "2008-07-19,-1,1,10\n"
    "2008-07-20,-1,2,10\n"
    "2008-07-21,1,5,10\n"
    "2008-07-22,1,6,10\n"
)


def test_health():
    """Check backend health endpoint."""
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_predict_valid_csv():
    """Check analysis results from a valid CSV upload."""
    response = client.post(
        "/predict",
        files={"file": ("sample.csv", VALID_CSV, "text/csv")},
    )

    assert response.status_code == 200

    result = response.json()

    assert result["overview"]["total"] == 4
    assert result["overview"]["passed"] == 2
    assert result["overview"]["failed"] == 2
    assert result["overview"]["yield_rate"] == 50.0
    assert len(result["weekly_trend"]) == 2
    assert result["top_features"][0]["feature"] == "0"
    assert result["data_quality"]["feature_count"] == 2
    assert result["data_quality"]["constant_features"] == 1


@pytest.mark.parametrize(
    "content",
    [
        "Time,0\n2008-07-19,1\n",
        "Time,Pass/Fail,0\n2008-07-19,2,1\n",
        "",
    ],
)
def test_predict_invalid_csv(content):
    """Check that invalid CSV files return HTTP 422."""
    response = client.post(
        "/predict",
        files={"file": ("bad.csv", content, "text/csv")},
    )

    assert response.status_code == 422
    assert "detail" in response.json()


def test_predict_missing_file():
    """Check that a missing upload is rejected."""
    response = client.post("/predict")

    assert response.status_code == 422
