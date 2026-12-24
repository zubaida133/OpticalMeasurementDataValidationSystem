"""Fuzz testing for optical measurement statistics."""

import math
import sys

import atheris

with atheris.instrument_imports():
    from optical_validator.statistics import MeasurementStatistics

TEST_COUNT = 0


@atheris.instrument_func
def TestOneInput(data):
    global TEST_COUNT
    TEST_COUNT += 1

    fdp = atheris.FuzzedDataProvider(data)
    statistics = MeasurementStatistics()

    measurements = []
    count = fdp.ConsumeIntInRange(0, 50)

    for _ in range(count):
        wavelength = fdp.ConsumeIntInRange(380, 780)
        intensity = fdp.ConsumeIntInRange(0, 100000) / 1000

        measurements.append(
            {
                "wavelength": float(wavelength),
                "intensity": intensity,
            }
        )

    try:
        if not measurements:
            try:
                statistics.calculate_statistics(measurements)
            except ValueError:
                pass
            else:
                raise AssertionError("Empty dataset was accepted")

        else:
            result = statistics.calculate_statistics(measurements)

            assert result["count"] == len(measurements)
            assert result["std_intensity"] >= 0

            for value in result.values():
                assert math.isfinite(value)

            assert (
                result["min_wavelength"]
                <= result["mean_wavelength"]
                <= result["max_wavelength"]
            )

        valid_count = fdp.ConsumeIntInRange(-10, 1000)
        invalid_count = fdp.ConsumeIntInRange(-10, 1000)

        if valid_count < 0 or invalid_count < 0:
            try:
                statistics.calculate_success_rate(valid_count, invalid_count)
            except ValueError:
                pass
            else:
                raise AssertionError("Negative count was accepted")

        else:
            rate = statistics.calculate_success_rate(valid_count, invalid_count)

            assert 0 <= rate <= 100

            if valid_count + invalid_count == 0:
                assert rate == 0.0

    except Exception as error:
        print("\n=== CRASH DETECTED ===")
        print(f"Test Count: {TEST_COUNT}")
        print(f"Measurements: {measurements!r}")
        print(f"Unexpected exception: {error}")
        raise


if __name__ == "__main__":
    atheris.Setup(sys.argv, TestOneInput)
    atheris.Fuzz()
