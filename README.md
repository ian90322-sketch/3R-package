# SECOM Analytics

**Semiconductor Yield Monitoring & Process Analysis Dashboard**

3R Course Final Project

## 1. Project Overview

SECOM Analytics is a containerized data analysis application designed to help semiconductor manufacturing engineers monitor production yield, investigate candidate process features associated with defects, and evaluate data quality.

**Research question:** Which weeks show elevated defect rates, and which measured process features differ most between passed and failed samples?

**Intended user and decision:** Semiconductor process and quality engineers can use the results to prioritize time periods and process features for follow-up investigation and identify data-quality problems before further analysis. The results support exploratory investigation, not causal conclusions or automated production decisions.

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

Source: [UCI Machine Learning Repository — SECOM](https://archive.ics.uci.edu/dataset/179/secom)

Citation: McCann, M. & Johnston, A. (2008). SECOM [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C54305.

Dataset license: [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). The license permits sharing and adaptation with attribution. This repository uses a CSV-formatted version of the public SECOM data, rather than the original separate data and label text files. The table above describes the supplied CSV, which contains 590 numeric process-feature columns.

Dataset file:

`data/uci-secom_corrected.csv`

The Pass/Fail column uses:

- -1: Passed sample
- 1: Failed sample

Missing feature values are treated as missing values, not zeros.

### Expected Input

A CSV with a `Time` column containing valid timestamps, a `Pass/Fail` column containing -1 or 1, and at least one numeric process-feature column with a numeric column name (e.g. `0`, `1`, `2`). The committed example uses feature names `0` through `589`. The file must contain at least one data row. Missing feature values are permitted; invalid dates, labels and nonnumeric or infinite feature values are rejected.

### Expected Output

The CLI and API return a JSON analysis report. The frontend displays the corresponding tables and charts.

| JSON field | Meaning |
|---|---|
| `overview` | Total, passed and failed sample counts, yield and defect percentages |
| `weekly_trend` | Weekly sample counts and defect rates |
| `top_features` | Up to ten candidate process features ranked by the absolute pass/fail mean difference divided by overall sample standard deviation, subject to data-availability and variability checks |
| `data_quality` | Missing values, constant features and duplicate-row information |
| `cleaned_records` | Optional CLI-only export of validated records, ordered columns and dtypes for agreement verification |

The repository includes the committed SECOM CSV for valid-input testing and `data/bad_sample.csv` for invalid-input testing.

## 3. Features

- Manufacturing yield overview
- Pass/Fail distribution
- Weekly defect rate monitoring
- Top 10 candidate process features
- Missing value and constant feature analysis
- CSV validation and error handling
- Command-line and web interfaces
- Automated cross-environment agreement comparison
- Optional export of validated records, column names, and data types for engineering verification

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

Frontend source tag:

https://github.com/ian90322-sketch/secom-frontend/tree/v1.0.2

Backend Docker Hub:

https://hub.docker.com/r/ian410106/three_r_package/tags

Frontend Docker Hub:

https://hub.docker.com/r/ian410106/secom-frontend/tags

| Component | Version | Publication status |
|---|---|---|
| Backend | Git tag `v0.2.0`, Docker image `ian410106/three_r_package:0.2.0` | Published and pulled successfully |
| Frontend | Git tag `v1.0.2`, Docker image `ian410106/secom-frontend:v1.0.2` | Published and pulled successfully |

Backend release: [v0.2.0](https://github.com/ian90322-sketch/3R-package/releases/tag/v0.2.0), commit [`105dbc9b041f82c6994d3e154ebe2d5524ede9bf`](https://github.com/ian90322-sketch/3R-package/commit/105dbc9b041f82c6994d3e154ebe2d5524ede9bf).

Published backend image digest: `sha256:13d11d723e7c3166f82be00e52a8528cdb87f90008ac96f72bc15b751b6bafcd`.

Frontend release: [v1.0.2](https://github.com/ian90322-sketch/secom-frontend/releases/tag/v1.0.2).

Frontend tag commit: [`5852b36`](https://github.com/ian90322-sketch/secom-frontend/commit/5852b36).

Published frontend image digest: `sha256:b6ec2d88644b1cbf2535a1d09d7b55ee51c64cce0b849319cf09ef587d33e252`.

The published frontend image reports Python 3.12.16 and passes `python -m pip check`.

## 6. Quick Start

Requirements:

- Git
- Docker
- Docker Compose

The application is available on `main` and as the fixed release tag `v0.2.0`. The Compose file builds the backend from the local checkout and the frontend from the fixed Git tag `v1.0.2`. The backend health check must pass before the frontend starts. A clean clone of backend tag `v0.2.0` successfully started both services on December 7, 2026. Use the tagged checkout for the exact tested version.

```bash
git clone --branch v0.2.0 --single-branch \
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

Export a full report for agreement verification:

```bash
three_r_package --input data/uci-secom_corrected.csv \
  --include-cleaned-records > full_report.json
```

The optional flag includes `cleaned_records` (ordered `columns`, `dtypes`, and `rows`) in the JSON report. It uses the same validated DataFrame as the analysis. Dates are ISO-formatted strings, missing values are JSON `null`, and numeric values are not rounded by the exporter. The flag requires `--input` and does not change the default CLI or API response structure. For the supplied dataset, the export contains 1,567 rows and 592 columns, including 590 process features, with 41,951 missing feature values.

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

The CSV must be uploaded using the multipart field named `file`. A healthy backend returns `{"status":"ok"}` from `/health`. Invalid CSV input returns HTTP 422.

To start the API without Compose, install the package in an activated virtual environment and run:

```bash
uvicorn three_r_package.api:app --host 127.0.0.1 --port 8000
```

Swagger UI is available at http://127.0.0.1:8000/docs.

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

Verified local development results (December 7, 2026, including the new committed-dataset integration test):

| Test or Quality Metric | Result |
|---|---:|
| Unit tests | 75 passed |
| Integration tests | 21 passed |
| Total tests | 96 passed |
| Committed-dataset CLI integration test | Passed |
| Original agreement unit tests | 34 passed |
| Cleaned-record unit tests | 13 passed |
| Cleaned-record CLI integration tests | 4 passed |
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

The updated GitHub Actions workflow is configured to run automated tests and code-quality checks on pushes and pull requests. `make test-pytest` first measures unit-test coverage and then runs the entire test suite. The new integration test in `tests/integration/test_secom_cli.py` reads the committed SECOM CSV and verifies analysis results, including sample counts, derived rates using `pytest.approx`, weekly trend length, and feature ranking. The push and pull-request CI runs for finalization commit `4a749e6` passed, as observed in the GitHub Actions screenshot (runs #21 and #22).

GitHub Actions:

https://github.com/ian90322-sketch/3R-package/actions

## 11. Agreement Comparison Rules

The agreement module compares complete JSON analysis reports without dropping fields or rounding away differences.

Exact comparison is required for:

- All exported validated records (including raw feature values, row and column order, and declared column dtypes)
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

Cleaned-record export and comparison tests are in `tests/unit/test_cleaned_records.py`. CLI behavior is tested in `tests/integration/test_cleaned_records_cli.py`.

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

For full verification, generate every compared report with `--include-cleaned-records`. The default report is still supported, but comparing default reports alone does not verify the validated records. A raw feature difference of approximately 1e-10, a null replaced by zero, a changed date or data type, and changes to row or column ordering were deliberately tested and correctly rejected. Only the five declared derived fields receive tolerance; all cleaned-record numeric values are compared with zero tolerance.

## 12. Repeatability and Replicability

### Repeatability

Repeatability means agreement under the same execution conditions.

Two local runs were performed using the same dataset, code version (`99308e6`), and Python environment with `--include-cleaned-records`.

Result: PASS.

### Replicability

Replicability means agreement under slightly different execution conditions.

The same full-report analysis was executed locally and inside a Docker container built from development commit `99308e6`.

| Environment | Python | Package |
|---|---|---|
| Local virtual environment | 3.12.3 | 0.2.0 |
| Development Docker container | 3.10 series (exact version in `docker_python.txt`) | 0.2.0 |

Verified pre-release results:

| Comparison | Result |
|---|---|
| Local Run 1 vs. Local Run 2 | PASS |
| Local Run 1 vs. Docker Run | PASS |

All report fields, including 927,664 cleaned-record cells, 592 column names and 592 column dtype declarations, satisfied the declared agreement rules.

The comparison program returned exit code 0.

An earlier deliberately modified sample count was correctly rejected with exit code 1. The current cleaned-record checks also rejected eight distinct modifications; all nine manual checks (including the identical-report case) passed.

To reproduce the current development comparison from the repository root with the package installed in the active virtual environment:

```bash
EVIDENCE_DIR="$HOME/secom-evidence-full-$(git rev-parse --short HEAD)"
mkdir -p "$EVIDENCE_DIR"
three_r_package --input data/uci-secom_corrected.csv \
  --include-cleaned-records > "$EVIDENCE_DIR/local_run_1.json"
three_r_package --input data/uci-secom_corrected.csv \
  --include-cleaned-records > "$EVIDENCE_DIR/local_run_2.json"
docker build -t secom-backend:full-pre-release .
docker run --rm -v "$PWD/data:/data:ro" secom-backend:full-pre-release \
  --input /data/uci-secom_corrected.csv --include-cleaned-records \
  > "$EVIDENCE_DIR/docker_run.json"
python scripts/compare_results.py \
  "$EVIDENCE_DIR/local_run_1.json" \
  "$EVIDENCE_DIR/local_run_2.json" \
  "$EVIDENCE_DIR/docker_run.json"
```

### Reproducibility

In this course, reproducibility means agreement under substantially different conditions.

Independent reproduction and new-data experiments are outside the scope of the required final demonstration.

### Formal release verification — December 7, 2026

The tagged backend `v0.2.0` at commit `105dbc9b041f82c6994d3e154ebe2d5524ede9bf` was cloned into a new directory and installed in a fresh Python 3.12.3 virtual environment using the committed requirements and `pip install .`. The published Docker Hub image `ian410106/three_r_package:0.2.0` uses Python 3.10.22. All runs used the full-report CLI option `--include-cleaned-records`.

| Comparison (reference: fresh local run 1) | Result | Exit code |
|---|---|---:|
| Fresh local run 2 — repeatability | PASS | 0 |
| Published Docker image — replicability | PASS | 0 |
| Original development environment — additional replicability check | PASS | 0 |

The comparison program reported `PASS: All fields agree.` for each candidate, including the 1,567 × 592 validated records (927,664 cells), column names, dtypes, ordering, missing values, and derived outputs under the declared rules. No tolerance was widened. These are consistency checks, not proof of scientific validity. Dataset fingerprints and environment records are retained with the reports.

## 13. Docker Release

The GitHub Actions workflow is configured to build, test, and publish a Docker image when a valid release tag is pushed after merging to main.

Published backend release: [`v0.2.0`](https://github.com/ian90322-sketch/3R-package/releases/tag/v0.2.0).

Published Docker Hub image: `ian410106/three_r_package:0.2.0`.

The image was pulled successfully, and the fresh installation and full-report comparison passed. To repeat the formal verification, use a new directory (do not overwrite an existing checkout):

```bash
git clone --branch v0.2.0 --single-branch \
  https://github.com/ian90322-sketch/3R-package.git secom-release
cd secom-release
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip install .
python -m pip check

EVIDENCE_DIR=$(mktemp -d "$HOME/secom-release-evidence-XXXXXX")
three_r_package --input data/uci-secom_corrected.csv \
  --include-cleaned-records > "$EVIDENCE_DIR/local_run_1.json"
three_r_package --input data/uci-secom_corrected.csv \
  --include-cleaned-records > "$EVIDENCE_DIR/local_run_2.json"
docker pull ian410106/three_r_package:0.2.0
docker run --rm -v "$PWD/data:/data:ro" \
  ian410106/three_r_package:0.2.0 \
  --input /data/uci-secom_corrected.csv --include-cleaned-records \
  > "$EVIDENCE_DIR/docker_run.json"
python scripts/compare_results.py \
  "$EVIDENCE_DIR/local_run_1.json" \
  "$EVIDENCE_DIR/local_run_2.json" \
  "$EVIDENCE_DIR/docker_run.json"
```

The published-image CLI check is separate from the clean-clone Compose demonstration, which builds the backend from the tagged checkout and the frontend from its fixed source tag.

## 14. Engineering Evidence

### Previously Recorded Full-report Development Version

- Tested commit: [`99308e6`](https://github.com/ian90322-sketch/3R-package/commit/99308e6) (full SHA recorded in `commit_sha.txt`).
- [GitHub Actions Run #19](https://github.com/ian90322-sketch/3R-package/actions/runs/47795185555): successful testing and formatting checks.
- [Backend Pull Request #4](https://github.com/ian90322-sketch/3R-package/pull/4): merged into main at `105dbc9`; initial peer approval was reported. Substantive review comments, review of the latest changes, and evidence of an outbound peer review have not been established.
- Release job not executed because this is a feature-branch push, not a release tag.

### Latest Local Finalization Checks

- 96 automated tests passed (75 unit and 21 integration tests), with one Starlette deprecation warning.
- isort, Black, Flake8, Pylint (10/10), and Hadolint passed.
- The committed-dataset CLI integration test passed.
- `docker compose config` confirms the frontend build tag `v1.0.2`, backend health dependency, and `BACKEND_URL=http://backend:8000`.
- The locally built Python 3.12 frontend successfully analyzed the valid SECOM CSV through the backend on a shared Docker network.
- The published frontend image `v1.0.2` was pulled successfully and passed the Python version and dependency checks.
- The finalization changes were committed as `4a749e6`, passed push and PR CI, and were merged into `main` as `105dbc9`. The formal release verification is recorded below. The standalone backend-unavailable case was observed during development; it was not separately rerun against the final tagged frontend.

### Full-report Pre-release Evidence

Local evidence directory: `~/secom-evidence-full-99308e6/`

13 evidence files were captured for the full-report comparison on December 7, 2026. The three JSON captures occupy about 41 MB in total. These files remain local, outside the repository; the paths below are for live evidence inspection, not public download links.

| File | Description |
|---|---|
| commit_sha.txt | Full tested Git SHA |
| dataset_sha256.txt | Input CSV fingerprint |
| local_python.txt | Local Python version |
| local_dependencies.txt | Local dependency versions |
| local_run_1.json | Full reference report |
| local_run_2.json | Full repeated report |
| repeatability.txt | Local comparison result |
| docker_python.txt | Docker Python version |
| docker_dependencies.txt | Docker dependency versions |
| docker_image_id.txt | Development image identifier |
| docker_run.json | Full Docker report |
| replicability.txt | Local versus Docker comparison |
| agreement_report.txt | Combined comparison, both candidates PASS |

### Earlier Development Evidence

Local evidence directory: `~/secom-evidence-pre-release-aSMaOZ/`

- [`e759f8611d348ea0c2f62a42be9326ed453c1e08`](https://github.com/ian90322-sketch/3R-package/commit/e759f8611d348ea0c2f62a42be9326ed453c1e08): earlier analysis-report comparison, clean clone and environment-path checks (CI Run #17).
- [`c75a90c`](https://github.com/ian90322-sketch/3R-package/commit/c75a90c): [CI Run #18](https://github.com/ian90322-sketch/3R-package/actions/runs/47673884379) and main working-copy Dashboard verification.

Earlier files include analysis-only JSON captures, environment fingerprints, `clean_clone_sha.txt`, `clean_clone_services.txt`, `clean_clone_logs.txt`, `clean_clone_health.txt`, `invalid_input_response.txt`, `git_ignore_check.txt`, `git_tracked_env_check.txt`, `git_env_history.txt`, and `git_env_history_paths.txt`.

The Dashboard verification files saved in the earlier evidence directory include `dashboard_services.txt`, `dashboard_logs.txt`, `dashboard_http_requests.txt`, `dashboard_health.txt`, `dashboard_backend_url.txt`, and `dashboard_commit_sha.txt`. The valid and invalid requests were observed returning HTTP 200 and 422 respectively; recovery was reported successful after rerunning the valid input. The final tagged version was subsequently verified as described below.

### Formal Release Evidence

- [Finalization commit `4a749e6`](https://github.com/ian90322-sketch/3R-package/commit/4a749e6): push and pull-request CI passed.
- [Recorded finalization CI run](https://github.com/ian90322-sketch/3R-package/actions/runs/47845279461). The other run's distinct URL has not yet been recorded.
- [Merged PR #4](https://github.com/ian90322-sketch/3R-package/pull/4) and [tested merge commit `105dbc9`](https://github.com/ian90322-sketch/3R-package/commit/105dbc9b041f82c6994d3e154ebe2d5524ede9bf).
- [Backend release v0.2.0](https://github.com/ian90322-sketch/3R-package/releases/tag/v0.2.0) and [frontend release v1.0.2](https://github.com/ian90322-sketch/secom-frontend/releases/tag/v1.0.2).
- [Backend Actions](https://github.com/ian90322-sketch/3R-package/actions) and [Frontend Actions](https://github.com/ian90322-sketch/secom-frontend/actions). Exact main-merge and release workflow run permalinks still need to be recorded; the successful Docker pulls establish image availability.

Local evidence directory: `~/secom-evidence-release-v0.2.0-yvkICO/`. These captures remain outside Git and are available for live inspection on the demonstration machine, not public download.

| Files | Evidence |
|---|---|
| `commit_sha.txt`, `git_tag.txt`, `dataset_sha256.txt` | Tested release and input fingerprint |
| `local_python.txt`, `local_dependencies.txt`, `local_pip_check.txt`, `local_package_version.txt` | Fresh installation environment |
| `local_run_1.json`, `local_run_2.json`, `repeatability.txt` | Reference, repeated run, PASS |
| `docker_image_inspect.json`, `docker_python.txt`, `docker_dependencies.txt`, `docker_run.json`, `replicability.txt` | Published-image identity, environment, output, PASS |
| `agreement_report.txt` | Both fresh-repeat and published-image comparisons PASS, exit code 0 |
| `original_environment_run.json`, `original_vs_fresh.txt`, `original_commit_sha.txt`, `original_python.txt`, `original_dependencies.txt`, `original_dataset_sha256.txt` | Original development environment comparison PASS, exit code 0; associated fingerprints |
| `final_services.txt`, `final_compose_logs.txt`, `final_health.txt`, `final_http_requests.txt`, `final_swagger.txt` | Tagged clean-clone startup, health, Swagger status, and request sequence |

Clean-clone system acceptance: backend healthy at port 8000; frontend running at port 8501; `/health` returned HTTP 200 with `{"status":"ok"}`; `/docs` returned HTTP 200. Backend logs recorded three consecutive `/predict` responses: HTTP 200, HTTP 422, HTTP 200, consistent with valid input, invalid input, and recovery.

### Final Showcase Evidence Status

| Requirement | Status |
|---|---|
| Local package installation and automated tests | Verified; 96 tests passed |
| Push and pull-request CI | Passed for `4a749e6` |
| Tagged fresh installation | PASS at `105dbc9` |
| Full-report repeatability | PASS |
| Full-report published Docker replicability | PASS |
| Original vs fresh environment comparison | PASS |
| Published Docker images | Both pulled successfully |
| Tagged clean-clone startup | Backend healthy, frontend running |
| Health and Swagger | HTTP 200 |
| Valid / invalid / recovery requests | HTTP 200 / 422 / 200 |
| Environment file management | Verified for checked paths; comprehensive credential-history review not established |
| Release CI evidence permalinks | Actions pages linked; exact release-run URLs not yet recorded |
| Peer review and collaboration | Initial approval reported; substantive and outbound review evidence remains incomplete |
| Live final presentation | Not yet performed |

This README records verification of the fixed release `v0.2.0`. Documentation updates after the release do not change its code, tag, or Docker image.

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

## 17. Project Member

| Name | GitHub username | Role |
|---|---|---|
| Ian Shih | [ian90322-sketch](https://github.com/ian90322-sketch) | Individual project author |

3R Course Final Project
