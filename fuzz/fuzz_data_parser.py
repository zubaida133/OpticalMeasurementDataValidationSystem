"""Fuzz testing for optical measurement data parsing."""

import sys
import tempfile
from pathlib import Path

import atheris

with atheris.instrument_imports():
    from optical_validator.data_parser import OpticalDataParser
    from optical_validator.validator import InvalidMeasurementError

TEST_COUNT = 0


@atheris.instrument_func
def TestOneInput(data):
    global TEST_COUNT
    TEST_COUNT += 1

    parser = OpticalDataParser()
    text = data.decode("utf-8", errors="replace")

    try:
        # Test individual measurement rows.
        values = text.split(",", 1)

        row = {
            "wavelength": values[0],
            "intensity": values[1] if len(values) > 1 else "",
        }

        try:
            parser.parse_row(row)
        except InvalidMeasurementError:
            pass

        # Test complete CSV files.
        with tempfile.TemporaryDirectory() as directory:
            file_path = Path(directory) / "measurements.csv"
            file_path.write_text(text, encoding="utf-8")

            try:
                result = parser.parse_csv(file_path)

                assert "valid" in result
                assert "invalid" in result

            except InvalidMeasurementError:
                pass

    except Exception as error:
        print("\n=== CRASH DETECTED ===")
        print(f"Test Count: {TEST_COUNT}")
        print(f"Input: {text!r}")
        print(f"Unexpected exception: {error}")
        raise


if __name__ == "__main__":
    atheris.Setup(sys.argv, TestOneInput)
    atheris.Fuzz()
