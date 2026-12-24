"""Fuzz testing for optical measurement validation."""

import sys

import atheris

with atheris.instrument_imports():
    from optical_validator.validator import (
        InvalidMeasurementError,
        OpticalMeasurementValidator,
    )

TEST_COUNT = 0


def TestOneInput(data):
    """Test optical validation using generated inputs."""
    global TEST_COUNT
    TEST_COUNT += 1

    fdp = atheris.FuzzedDataProvider(data)

    wavelength = fdp.ConsumeFloat()
    intensity = fdp.ConsumeFloat()

    validator = OpticalMeasurementValidator()

    try:
        validator.validate_measurement(wavelength, intensity)

    except InvalidMeasurementError:
        # Invalid measurements are expected.
        pass

    except Exception as error:
        print("\n=== CRASH DETECTED ===")
        print(f"Test Count: {TEST_COUNT}")
        print(f"Wavelength: {wavelength}")
        print(f"Intensity: {intensity}")
        print(f"Unexpected exception: {error}")
        raise


if __name__ == "__main__":
    atheris.Setup(sys.argv, TestOneInput)
    atheris.Fuzz()
