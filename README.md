# SECOM Analytics

**Semiconductor Yield Monitoring & Process Analysis Dashboard**

3R Course Final Project

## 1. Project Overview

SECOM Analytics is a containerized data analysis application designed to help semiconductor manufacturing engineers monitor production yield, investigate candidate process features associated with defects, and evaluate data quality.

The application uses the publicly available UCI SECOM semiconductor manufacturing dataset.

## 2. Dataset

- Total samples: 1,567
- Process features: 590
- Passed samples: 1,463
- Failed samples: 104
- Overall yield rate: 93.36%
- Overall defect rate: 6.64%

Source: https://archive.ics.uci.edu/dataset/179/secom

## 3. Features

- Manufacturing yield overview
- Pass/Fail distribution
- Weekly defect rate monitoring
- Top 10 candidate process features
- Missing value and constant feature analysis
- CSV validation and error handling
- Command-line and web interfaces

## 4. System Architecture

The system consists of two Docker containers connected through Docker Compose.

**Frontend:** Streamlit, Plotly, Requests

**Backend:** Python package, Pandas, FastAPI, Uvicorn

**Deployment:** Docker, Docker Compose, GitHub Actions

Data flow:

CSV Upload → Streamlit → FastAPI → Python Package → JSON Response → Dashboard

All statistical calculations are performed by the backend. The frontend is responsible for user interaction and visualization.

## 5. Repositories

Backend:

https://github.com/ian90322-sketch/3R-package

Frontend:

https://github.com/ian90322-sketch/secom-frontend

Frontend version: v1.0.0

Docker Hub:

https://hub.docker.com/r/ian410106/three_r_package/tags

## 6. Quick Start

Requirements: Git, Docker and Docker Compose.

```bash
git clone https://github.com/ian90322-sketch/3R-package.git
cd 3R-package
docker compose up --build
```

After the services start, open:

- Dashboard: http://localhost:8501
- API documentation: http://localhost:8000/docs
- Health check: http://localhost:8000/health

Upload `data/uci-secom_corrected.csv` and click Run Analysis.

Expected results:

| Metric | Value |
|---|---:|
| Total Samples | 1,567 |
| Passed | 1,463 |
| Failed | 104 |
| Yield Rate | 93.36% |
| Defect Rate | 6.64% |

To stop the application:

```bash
docker compose down
```

## 7. Command-Line Interface

Install the package:

```bash
pip install .
```

Run SECOM analysis:

```bash
three_r_package --input data/uci-secom_corrected.csv
```

Run descriptive statistics:

```bash
three_r_package --numbers "10,20,30,40,50"
```

Expected descriptive statistics include a mean of 30.00, a sample variance of 250.00, and a sum of 150.00.

## 8. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Check backend readiness |
| POST | /predict | Upload and analyze a CSV file |

The CSV must be uploaded using the multipart field named `file`.

Valid inputs return HTTP 200. Invalid inputs return HTTP 422 with an error message.

## 9. Testing

```bash
make install-dev
make test-all
```

Verified local development results:

- Unit tests: 28 passed
- Integration tests: 16 passed
- Total tests: 44 passed
- Unit test coverage: 64%
- SECOM analysis module coverage: 100%
- Pylint: 10/10

GitHub Actions performs automated testing and code quality checks.

Both valid and invalid CSV uploads have been tested through the dashboard. Local and Docker CLI outputs were identical.

## 10. Docker Release

The GitHub Actions workflow is configured to build, test and publish a Docker image when a valid release tag is pushed after merging to main.

Target backend release: v0.2.0

Docker Hub image:

`ian410106/three_r_package:0.2.0`

## 11. Real-World Applications

This dashboard can assist manufacturing engineers in:

- Monitoring production yield.
- Identifying periods with elevated defect rates.
- Prioritizing process variables for further investigation.
- Evaluating manufacturing data quality.
- Reducing repetitive manual reporting.

## 12. Limitations

The SECOM process variables are anonymized. Feature rankings indicate statistical differences between passed and failed samples, not confirmed causal relationships.

The application is an exploratory quality monitoring tool rather than a predictive machine learning system.

## 13. Author

Ian Shih

3R Course Final Project