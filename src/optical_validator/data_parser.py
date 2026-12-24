"""Parse and validate optical measurement data from CSV files."""

import csv

from .validator import (
    InvalidMeasurementError,
    OpticalMeasurementValidator,
)


class OpticalDataParser:
    """Read and validate optical measurement CSV data."""

    def __init__(self):
        self.validator = OpticalMeasurementValidator()

    def parse_row(self, row):
        """Convert and validate a single measurement row."""

        try:
            wavelength = float(row["wavelength"])
            intensity = float(row["intensity"])

        except (KeyError, ValueError, TypeError) as error:
            raise InvalidMeasurementError(
                "Missing or invalid measurement value"
            ) from error

        self.validator.validate_measurement(wavelength, intensity)

        return {
            "wavelength": wavelength,
            "intensity": intensity,
        }

    def parse_csv(self, file_path):
        """Read a CSV file and separate valid and invalid data."""

        valid_measurements = []
        invalid_measurements = []

        with open(file_path, "r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)

            required_columns = {"wavelength", "intensity"}

            if not required_columns.issubset(reader.fieldnames or []):
                raise InvalidMeasurementError("Required CSV columns are missing")

            for line_number, row in enumerate(reader, start=2):
                try:
                    measurement = self.parse_row(row)
                    valid_measurements.append(measurement)

                except InvalidMeasurementError as error:
                    invalid_measurements.append(
                        {
                            "line": line_number,
                            "data": row,
                            "error": str(error),
                        }
                    )

        return {
            "valid": valid_measurements,
            "invalid": invalid_measurements,
        }
