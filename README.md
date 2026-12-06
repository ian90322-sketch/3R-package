
# SECOM Analytics

**Semiconductor Yield Monitoring & Process Analysis Dashboard**

3R Course Final Project

## 1. Project Overview

SECOM Analytics is a containerized data analysis application designed to help semiconductor manufacturing engineers monitor production yield, investigate candidate process features associated with defects, and evaluate data quality.

The application uses the publicly available UCI SECOM semiconductor manufacturing dataset.

The project demonstrates how statistical analysis can be transformed into a tested, version-controlled, and deployable software application.

## 2. Dataset

| Metric | Value |
|---|---:|
| Total samples | 1,567 |
| Process features | 590 |
| Passed samples | 1,463 |
| Failed samples | 104 |
| Overall yield rate | 93.36% |
| Overall defect rate | 6.64% |

Source: https://archive.ics.uci.edu/dataset/179/secom

Dataset file:

`data/uci-secom_corrected.csv`

The Pass/Fail column uses:

- -1: Passed sample
- 1: Failed sample

Missing feature values are treated as missing values, not zeros.

## 3. Features

- Manufacturing yield overview
- Pass/Fail distribution
- Weekly defect rate monitoring
- Top 10 candidate process features
- Missing value and constant feature analysis
- CSV validation and error handling
- Command-line and web interfaces
- Automated cross-environment agreement comparison

## 4. System Architecture

The system consists of two Docker containers connected through Docker Compose.

- Frontend: Streamlit, Plotly, Requests
- Backend: Python package, Pandas, FastAPI, Uvicorn
- Deployment: Docker and Docker Compose
- Automation: GitHub Actions

Data flow:

```text
CSV Upload
    |
    v
Streamlit Frontend
    |
    | HTTP POST /predict
    v
FastAPI Backend
    |
    v
Python Package
    |
    v
JSON Response
    |
    v
Dashboard
```

All statistical calculations are performed by the backend.

The processing functions can also be executed independently through the command-line interface.

## 5. Repositories

Backend:

https://github.com/ian90322-sketch/3R-package

Frontend:

https://github.com/ian90322-sketch/secom-frontend

Frontend release:

https://github.com/ian90322-sketch/secom-frontend/tree/v1.0.0

Docker Hub:

https://hub.docker.com/r/ian410106/three_r_package/tags

## 6. Quick Start

Requirements:

- Git
- Docker
- Docker Compose

The application is currently available on the development branch.

```bash
git clone --branch feature/secom-analysis \
  https://github.com/ian90322-sketch/3R-package.git

cd 3R-package

docker compose up --build
```

After the services start, open:

- Dashboard: http://127.0.0.1:8501
- API documentation: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health

Upload `data/uci-secom_corrected.csv` and click Run Analysis.

Expected results:

| Metric | Value |
|---|---:|
| Total Samples | 1,567 |
| Passed | 1,463 |
| Failed | 104 |
| Yield Rate | 93.36% |
| Defect Rate | 6.64% |

To test invalid input, upload:

`data/bad_sample.csv`

The application should reject the CSV because it does not contain the required Pass/Fail column.

To stop the application:

```bash
docker compose down
```

## 7. Environment Configuration

The project provides a shareable `.env.example` file.

To create a local environment configuration:

```bash
cp .env.example .env
```

Default configuration:

```dotenv
BACKEND_URL=http://backend:8000
```

Docker Compose supplies this default even when a local `.env` file does not exist.

The frontend uses the backend service name to communicate through the internal Docker network.

The following files and directories are excluded from Git tracking:

- `.env`
- Local environment configuration files
- `.venv/`
- `venv/`

The `.dockerignore` file also excludes local environment files, virtual environments, and Git metadata from the Docker build context.

The checked Git history for these environment paths contains only the public `.env.example` file.

## 8. Command-Line Interface

Create a Python 3.12 virtual environment:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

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

Expected descriptive statistics include:

- Mean: 30.00
- Sample variance: 250.00
- Sum: 150.00

## 9. API Endpoints and Validation

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Check backend readiness |
| POST | /predict | Upload and analyze a CSV file |

The CSV must be uploaded using the multipart field named `file`.

Validation rules:

- Time and Pass/Fail columns are required.
- At least one data row is required.
- At least one numeric feature column is required.
- Dates must be valid and non-missing.
- Pass/Fail values must be either -1 or 1.
- Feature values must be numeric.
- Infinite feature values are rejected.
- Missing feature values are preserved as missing.

Check backend readiness:

```bash
curl -i http://127.0.0.1:8000/health
```

Test valid input:

```bash
curl -F "file=@data/uci-secom_corrected.csv" \
  http://127.0.0.1:8000/predict
```

Test invalid input:

```bash
curl -i -F "file=@data/bad_sample.csv" \
  http://127.0.0.1:8000/predict
```

Verified invalid-input response:

```text
HTTP/1.1 422 Unprocessable Entity
```

```json
{
  "detail": "bad_sample.csv: CSV must contain Time and Pass/Fail columns."
}
```

## 10. Automated Testing

Install development dependencies and run all checks:

```bash
make install-dev
make test-all
```

Verified development results:

| Test or Quality Metric | Result |
|---|---:|
| Unit tests | 62 passed |
| Integration tests | 16 passed |
| Total tests | 78 passed |
| Agreement unit tests | 34 passed |
| Overall unit test coverage | 74% |
| SECOM analysis coverage | 100% |
| Agreement module coverage | 100% |
| Pylint | 10/10 |

Additional checks:

- isort
- Black
- Flake8
- Hadolint

All checks passed.

One Starlette dependency deprecation warning remains and does not prevent the tests from passing.

The reported coverage is calculated using unit tests only.

GitHub Actions performs automated testing and code quality checks on pushed commits.

GitHub Actions:

https://github.com/ian90322-sketch/3R-package/actions

## 11. Agreement Comparison Rules

The agreement module compares complete JSON analysis reports without dropping fields or rounding away differences.

Exact comparison is required for:

- Sample counts
- Feature identifiers
- Dates
- JSON structure
- Data types
- Object field ordering
- Array lengths and ordering
- Null values
- Other non-declared numeric fields

Only the following derived decimal fields receive numerical tolerance:

| Field | Comparison |
|---|---|
| overview.yield_rate | Tolerance |
| overview.defect_rate | Tolerance |
| weekly_trend[].defect_rate | Tolerance |
| top_features[].score | Tolerance |
| data_quality.missing_rate | Tolerance |

The declared tolerance is:

```text
abs(actual - expected)
    <= max(1e-9, 1e-9 * abs(expected))
```

The first output is always the reference.

The agreement module is implemented in:

`src/three_r_package/agreement.py`

The comparison script is:

`scripts/compare_results.py`

Agreement tests are located in:

`tests/unit/test_agreement.py`

Example:

```bash
python scripts/compare_results.py \
  local_run_1.json \
  local_run_2.json \
  docker_run.json
```

Exit codes:

- 0: All reports agree
- 1: Differences detected
- 2: Input file or JSON parsing error

The comparison covers the declared analysis report returned by the application.

## 12. Repeatability and Replicability

### Repeatability

Repeatability means agreement under the same execution conditions.

Two local runs were performed using the same dataset, code version, and Python environment.

Result: PASS.

### Replicability

Replicability means agreement under slightly different execution conditions.

The same analysis was executed locally and inside a Docker container.

| Environment | Python | Package |
|---|---|---|
| Local virtual environment | 3.12.3 | 0.2.0 |
| Development Docker container | 3.10.22 | 0.2.0 |

Verified pre-release results:

| Comparison | Result |
|---|---|
| Local Run 1 vs. Local Run 2 | PASS |
| Local Run 1 vs. Docker Run | PASS |

All report fields satisfied the declared agreement rules.

The comparison program returned exit code 0.

A deliberately modified sample count was also tested. The comparison program correctly detected the difference and returned exit code 1.

### Reproducibility

In this course, reproducibility means agreement under substantially different conditions.

Independent reproduction and new-data experiments are outside the scope of the required final demonstration.

Formal replicability verification using a tagged Git Release installed in a fresh virtual environment and the published Docker image remains pending.

## 13. Docker Release

The GitHub Actions workflow is configured to build, test, and publish a Docker image when a valid release tag is pushed after merging to main.

Target backend release:

`v0.2.0`

Target Docker Hub image:

`ian410106/three_r_package:0.2.0`

Current status: Pending formal release.

After publication, install the tagged package in a fresh environment:

```bash
python3.12 -m venv ~/secom-release-venv

source ~/secom-release-venv/bin/activate

pip install \
  "git+https://github.com/ian90322-sketch/3R-package.git@v0.2.0"

three_r_package --input data/uci-secom_corrected.csv
```

After the Docker image is published:

```bash
docker pull ian410106/three_r_package:0.2.0

docker run --rm \
  -v "$PWD/data:/data:ro" \
  ian410106/three_r_package:0.2.0 \
  --input /data/uci-secom_corrected.csv
```

These commands describe the planned formal release verification and have not yet been verified against the published 0.2.0 release.

## 14. Engineering Evidence

### Tested Development Version

Tested commit SHA:

`e759f8611d348ea0c2f62a42be9326ed453c1e08`

Commit:

https://github.com/ian90322-sketch/3R-package/commit/e759f8611d348ea0c2f62a42be9326ed453c1e08

GitHub Actions workflow run: #17

Result: Successful testing and formatting checks.

The release job was skipped because no release tag was pushed.

### Pre-release Evidence Files

A total of 22 evidence files were captured.

Local evidence directory:

`~/secom-evidence-pre-release-aSMaOZ/`

These files are development evidence stored locally and are not yet published in the repository.

| File | Description |
|---|---|
| commit_sha.txt | Tested Git commit |
| dataset_sha256.txt | Input dataset fingerprint |
| local_python.txt | Local Python version |
| local_dependencies.txt | Local dependencies |
| local_run_1.json | Reference analysis output |
| local_run_2.json | Repeated local output |
| repeatability.txt | Repeatability comparison |
| docker_python.txt | Docker Python version |
| docker_dependencies.txt | Docker dependencies |
| docker_image_id.txt | Docker image identifier |
| docker_run.json | Docker analysis output |
| replicability.txt | Cross-environment comparison |
| agreement_report.txt | Combined comparison report |
| clean_clone_sha.txt | Clean clone commit SHA |
| clean_clone_services.txt | Running Docker services |
| clean_clone_logs.txt | Container logs |
| clean_clone_health.txt | HTTP health response |
| invalid_input_response.txt | HTTP 422 response |
| git_ignore_check.txt | Git ignore verification |
| git_tracked_env_check.txt | Tracked environment files |
| git_env_history.txt | Environment file history |
| git_env_history_paths.txt | Historical environment paths |

### Final Showcase Evidence Status

| Requirement | Status |
|---|---|
| Local package installation | Verified |
| Local automated tests | Verified |
| Hosted CI for development commit | Verified |
| Development repeatability | PASS |
| Development Docker replicability | PASS |
| Clean clone and container startup | Verified |
| Backend health response | HTTP 200 |
| Invalid CSV rejection | HTTP 422 |
| Environment file management | Verified for checked paths |
| Latest clean-clone browser demonstration | Pending confirmation |
| Formal Release installation | Pending |
| Published Docker image verification | Pending |
| Final CI and evidence permalinks | Pending |
| Peer review and collaboration evidence | Pending |

Final release evidence will be captured separately using the final demonstrated commit.

## 15. Real-World Applications

This dashboard can assist manufacturing engineers in:

- Monitoring production yield.
- Identifying periods with elevated defect rates.
- Prioritizing process variables for further investigation.
- Evaluating manufacturing data quality.
- Reducing repetitive manual reporting.

## 16. Limitations

The SECOM process variables are anonymized.

Feature rankings indicate statistical differences between passed and failed samples, not confirmed causal relationships.

The application is an exploratory quality monitoring tool rather than a predictive machine learning system.

Agreement tests establish consistency of the declared processing outputs, not scientific validity.

## 17. Author

Ian Shih

3R Course Final Project
