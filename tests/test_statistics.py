import pytest

from optical_validator.statistics import MeasurementStatistics


def test_calculate_statistics():
    stats = MeasurementStatistics()

    measurements = [
        {"wavelength": 400.0, "intensity": 0.2},
        {"wavelength": 500.0, "intensity": 0.4},
        {"wavelength": 600.0, "intensity": 0.6},
    ]

    result = stats.calculate_statistics(measurements)

    assert result["mean_intensity"] == pytest.approx(0.4)
    assert result["min_intensity"] == pytest.approx(0.2)
    assert result["max_intensity"] == pytest.approx(0.6)


def test_success_rate():
    stats = MeasurementStatistics()

    assert stats.calculate_success_rate(8, 2) == pytest.approx(80.0)


def test_zero_total():
    stats = MeasurementStatistics()

    assert stats.calculate_success_rate(0, 0) == 0


def test_full_success_rate():
    stats = MeasurementStatistics()

    assert stats.calculate_success_rate(10, 0) == pytest.approx(100.0)
