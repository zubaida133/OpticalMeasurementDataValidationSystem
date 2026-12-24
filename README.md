
# Optical Measurement Data Validation System

[![Unit Tests and Coverage](https://github.com/zubaida133/OpticalMeasurementDataValidationSystem/actions/workflows/unit-tests.yml/badge.svg?branch=main)](https://github.com/zubaida133/OpticalMeasurementDataValidationSystem/actions/workflows/unit-tests.yml)
[![Lint and Format Check](https://github.com/zubaida133/OpticalMeasurementDataValidationSystem/actions/workflows/lint-check.yml/badge.svg?branch=main)](https://github.com/zubaida133/OpticalMeasurementDataValidationSystem/actions/workflows/lint-check.yml)
[![Static Type Check](https://github.com/zubaida133/OpticalMeasurementDataValidationSystem/actions/workflows/type-check.yml/badge.svg?branch=main)](https://github.com/zubaida133/OpticalMeasurementDataValidationSystem/actions/workflows/type-check.yml)
[![Optical Measurement Fuzz Testing](https://github.com/zubaida133/OpticalMeasurementDataValidationSystem/actions/workflows/fuzzing.yml/badge.svg?branch=main)](https://github.com/zubaida133/OpticalMeasurementDataValidationSystem/actions/workflows/fuzzing.yml)
![Python](https://img.shields.io/badge/Python-3.12-blue)
![Fuzzing Statement Coverage](https://img.shields.io/badge/Fuzzing%20Statement%20Coverage-100%25-brightgreen)

## Project Overview

The Optical Measurement Data Validation System is a Python-based software system designed to validate and analyze optical measurement data stored in CSV files.

The system identifies invalid measurements and calculates statistical summaries of valid data. It is inspired by optical measurement applications and demonstrates automated software quality assurance through Continuous Integration (CI).

## Features

- CSV measurement data processing
- Wavelength range validation
- Intensity validation
- Detection of missing and non-numeric values
- Detection of NaN and infinite values
- Statistical analysis of valid measurements
- Detailed invalid measurement reporting
- Automated fuzz testing of measurement processing
- Automated coverage report generation

## Continuous Integration

The project integrates four automated quality assurance workflows using GitHub Actions.

| CI Build | Tool | Purpose |
|---|---|---|
| CI 1: Unit Tests and Coverage | Pytest, pytest-cov | Automated functional testing and statement coverage measurement |
| CI 2: Lint and Format Check | Ruff | Code quality and formatting verification |
| CI 3: Static Type Check | Mypy | Static detection of potential type-related errors |
| CI 4: Optical Measurement Fuzz Testing | Atheris, Coverage.py | Robustness testing using generated and mutated inputs |

The workflows provide automated feedback on source code changes and help maintain software reliability.

## CI Workflow Configuration

All workflow configuration files are located in `.github/workflows/`.

| Workflow | Configuration File |
|---|---|
| Unit Tests and Coverage | `unit-tests.yml` |
| Lint and Format Check | `lint-check.yml` |
| Static Type Check | `type-check.yml` |
| Optical Measurement Fuzz Testing | `fuzzing.yml` |

The CI environment uses Python 3.12 and Ubuntu-based GitHub Actions runners.

## Verification Results

All four CI workflows passed successfully in the verified GitHub Actions run.

| Quality Assurance Process | Result |
|---|---|
| Unit testing | Passed |
| Ruff lint checking | Passed |
| Ruff formatting | Passed |
| Mypy static type checking | Passed |
| Measurement validator fuzzing | Passed |
| Data parser fuzzing | Passed |
| Statistical analysis fuzzing | Passed |
| Fuzzing corpus replay statement coverage | 100% |

## Fuzz Testing

The project uses Atheris, a coverage-guided Python fuzzing engine, to exercise three major components:

- Optical measurement validator
- CSV measurement data parser
- Statistical analysis module

Seed inputs and generated corpus inputs are used to explore normal, abnormal, and boundary-case behavior.

Corpus replay is used to collect Python statement coverage and generate HTML and XML coverage reports.

### Coverage Improvement

| Development Stage | Statement Coverage |
|---|---:|
| Initial fuzzing implementation | 59% |
| Improved fuzz targets and seed corpus | 99% |
| Final deterministic edge-case seed | 100% |

The final uncovered statement was associated with the zero-count edge case in the statistical success-rate calculation.

Adding a deterministic seed for this edge case enabled complete statement coverage during corpus replay.

### Final Fuzzing Coverage

| Module | Statements | Missing | Coverage |
|---|---:|---:|---:|
| `__init__.py` | 4 | 0 | 100% |
| `data_parser.py` | 28 | 0 | 100% |
| `statistics.py` | 17 | 0 | 100% |
| `validator.py` | 22 | 0 | 100% |
| **Total** | **71** | **0** | **100%** |

The final result demonstrates that all measured executable statements were exercised during corpus replay. Complete statement coverage does not guarantee complete branch coverage or the absence of software defects.

## Installation

Python 3.12 is recommended to match the CI environment.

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

## Generating a Unit Test Coverage Report

```bash
python -m pytest --cov=optical_validator --cov-report=term-missing --cov-report=html
```

## Code Quality Checks

```bash
python -m ruff check src tests main.py
python -m ruff format --check src tests main.py
python -m mypy src
```

## Fuzzing Artifacts

The fuzz testing workflow uploads its results as a GitHub Actions artifact named `optical-fuzzing-results`.

The generated artifacts include:

- Fuzz testing execution logs
- Generated input corpora
- Coverage summary
- HTML coverage report
- XML coverage report
- Crash artifacts, if generated

The artifacts can be downloaded from the corresponding workflow run in the GitHub Actions tab.

## Benefits of Continuous Integration

- Early detection of software regressions
- Automated verification of measurement validation logic
- Improved code consistency and maintainability
- Detection of potential type-related issues
- Robustness testing against unexpected inputs
- Identification of previously uncovered edge cases
- Reproducible software quality assurance
- Automated generation of testing evidence

## Academic Purpose

This project was developed as part of the Software Systems Development course at Nara Institute of Science and Technology (NAIST).

It demonstrates the application of continuous integration, automated testing, static analysis, and coverage-guided fuzzing to an optical measurement data processing system.
