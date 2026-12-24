"""Main application for optical measurement data validation."""

from pathlib import Path

from src.optical_validator import (
    MeasurementStatistics,
    OpticalDataParser,
)


def main():
    """Run the optical measurement validation system."""

    print("=" * 55)
    print("OPTICAL MEASUREMENT DATA VALIDATION SYSTEM")
    print("=" * 55)

    file_path = Path(__file__).resolve().parent / "data" / "sample_measurements.csv"

    parser = OpticalDataParser()
    statistics = MeasurementStatistics()

    results = parser.parse_csv(file_path)

    valid = results["valid"]
    invalid = results["invalid"]

    success_rate = statistics.calculate_success_rate(len(valid), len(invalid))

    print("\n--- Validation Summary ---")
    print(f"Total measurements: {len(valid) + len(invalid)}")
    print(f"Valid measurements: {len(valid)}")
    print(f"Invalid measurements: {len(invalid)}")
    print(f"Validation success rate: {success_rate:.2f}%")

    print("\n--- Measurement Statistics ---")

    if valid:
        summary = statistics.calculate_statistics(valid)

        for key, value in summary.items():
            label = key.replace("_", " ").title()

            if isinstance(value, float):
                print(f"{label}: {value:.4f}")
            else:
                print(f"{label}: {value}")
    else:
        print("No valid measurements available")

    print("\n--- Invalid Measurement Details ---")

    for item in invalid:
        print(f"Line {item['line']}: {item['error']}")
        print(f"Data: {item['data']}")

    print("\nValidation completed successfully.")


if __name__ == "__main__":
    main()
