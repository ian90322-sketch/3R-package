

# 3R-package

A Python command-line tool for descriptive statistics.

## Features

- Count
- Mean
- Median
- Sample variance
- Sample standard deviation
- Minimum and maximum
- Range
- Sum

## Installation

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install .
```

## Usage

```bash
three_r_package --numbers "10,20,30,40,50"
```

## Example Output

```text
Count               : 5
Mean                : 30.00
Median              : 30.00
Sample Variance     : 250.00
Sample Std Dev      : 15.81
Minimum             : 10.00
Maximum             : 50.00
Range               : 40.00
```

## Requirements

- Python 3.10 or above
- Click

## Author

Ian Shih

## Release 0.1.0

The Docker image provides a reproducible environment for calculating descriptive statistics.

### Pull the Docker image

```bash
docker pull ian410106/three_r_package:0.1.0
```

### Run the Docker image

```bash
docker run --rm ian410106/three_r_package:0.1.0 --numbers "10,20,30,40,50"
```

### Expected output

```text
Descriptive Statistics
------------------------------
Count               : 5
Mean                : 30.00
Median              : 30.00
Sample Variance     : 250.00
Sample Std Dev      : 15.81
Minimum             : 10.00
Maximum             : 50.00
Range               : 40.00
Sum                 : 150.00
```

- Package version: 0.1.0
- Git tag: v0.1.0
- Docker Hub: https://hub.docker.com/r/ian410106/three_r_package
