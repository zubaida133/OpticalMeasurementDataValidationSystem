"""Fuzz testing for optical measurement data parsing."""

import sys

import atheris

with atheris.instrument_imports():
    from optical_validator.data_parser import OpticalDataParser
    from optical_validator.validator import InvalidMeasurementError

TEST_COUNT = 0


def TestOneInput(data):
    """Test measurement parsing using generated input strings."""
    global TEST_COUNT
    TEST_COUNT += 1

    fdp = atheris.FuzzedDataProvider(data)

    wavelength = fdp.ConsumeUnicodeNoSurrogates(100)
    intensity = fdp.ConsumeUnicodeNoSurrogates(100)

    row = {
        "wavelength": wavelength,
        "intensity": intensity,
    }

    parser = OpticalDataParser()

    try:
        parser.parse_row(row)

    except InvalidMeasurementError:
        # Invalid measurement data is expected.
        pass

    except Exception as error:
        print("\n=== CRASH DETECTED ===")
        print(f"Test Count: {TEST_COUNT}")
        print(f"Input row: {row!r}")
        print(f"Unexpected exception: {error}")
        raise


if __name__ == "__main__":
    atheris.Setup(sys.argv, TestOneInput)
    atheris.Fuzz()
