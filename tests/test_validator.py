import pytest

from optical_validator.validator import (
    InvalidMeasurementError,
    OpticalMeasurementValidator,
)


def test_valid_measurement():
    validator = OpticalMeasurementValidator()
    validator.validate_measurement(550, 0.8)


@pytest.mark.parametrize("wavelength", [380, 780])
def test_boundary_wavelength(wavelength):
    validator = OpticalMeasurementValidator()
    validator.validate_measurement(wavelength, 0.5)


@pytest.mark.parametrize("wavelength", [200, 379, 781, 900])
def test_invalid_wavelength(wavelength):
    validator = OpticalMeasurementValidator()

    with pytest.raises(InvalidMeasurementError):
        validator.validate_measurement(wavelength, 0.5)


def test_negative_intensity():
    validator = OpticalMeasurementValidator()

    with pytest.raises(InvalidMeasurementError):
        validator.validate_measurement(550, -0.5)


def test_zero_intensity():
    validator = OpticalMeasurementValidator()
    validator.validate_measurement(550, 0)


@pytest.mark.parametrize("value", [float("nan"), float("inf")])
def test_non_finite_wavelength(value):
    validator = OpticalMeasurementValidator()

    with pytest.raises(InvalidMeasurementError):
        validator.validate_measurement(value, 0.5)


@pytest.mark.parametrize("value", [float("nan"), float("inf")])
def test_non_finite_intensity(value):
    validator = OpticalMeasurementValidator()

    with pytest.raises(InvalidMeasurementError):
        validator.validate_measurement(550, value)
