# Optical Measurement Data Validation System

## Project Overview

The Optical Measurement Data Validation System is a Python-based software project designed to validate and analyze optical measurement data stored in CSV files.

The system identifies invalid measurements and calculates statistical summaries of valid data. The project is inspired by optical measurement applications and demonstrates automated software quality assurance through Continuous Integration (CI).

## Features

- CSV measurement data processing
- Wavelength range validation
- Intensity validation
- Detection of missing and non-numeric values
- Detection of NaN and infinite values
- Statistical analysis of valid measurements
- Detailed invalid measurement reporting

## Software Quality Assurance

The project uses three automated quality assurance processes:

| CI Build | Tool | Purpose |
|---|---|---|
| CI 1 | Pytest and Coverage | Automated unit testing and code coverage |
| CI 2 | Ruff | Code linting and formatting |
| CI 3 | Mypy | Static type checking |

## Local Verification Results

- Unit tests: 23 passed
- Statement coverage: 96%
- Ruff linting: All checks passed
- Ruff formatting: 8 files correctly formatted
- Mypy: No issues found in 4 source files

## Installation

```bash
python -m pip install -r requirements.txt
```

## Running the Application

```bash
python main.py
```

## Running Unit Tests

```bash
python -m pytest -v
```

## Generating a Coverage Report

```bash
python -m pytest --cov=optical_validator --cov-report=term-missing --cov-report=html
```

## Code Quality Checks

```bash
python -m ruff check src tests main.py
python -m ruff format --check src tests main.py
python -m mypy src
```

## Academic Purpose

This project was developed as part of a software system development assignment to demonstrate software validation, automated testing, code quality management, and continuous integration.