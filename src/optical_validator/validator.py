"""Validation of optical measurement data."""

import math


class InvalidMeasurementError(ValueError):
    """Raised when optical measurement data is invalid."""

    pass


class OpticalMeasurementValidator:
    """Validate wavelength and intensity measurements."""

    MIN_WAVELENGTH = 380.0
    MAX_WAVELENGTH = 780.0

    def validate_wavelength(self, wavelength):
        """Validate wavelength in nanometers."""

        if not math.isfinite(wavelength):
            raise InvalidMeasurementError("Wavelength must be finite")

        if not self.MIN_WAVELENGTH <= wavelength <= self.MAX_WAVELENGTH:
            raise InvalidMeasurementError("Wavelength is outside the valid range")

        return True

    def validate_intensity(self, intensity):
        """Validate optical intensity."""

        if not math.isfinite(intensity):
            raise InvalidMeasurementError("Intensity must be finite")

        if intensity < 0:
            raise InvalidMeasurementError("Intensity cannot be negative")

        return True

    def validate_measurement(self, wavelength, intensity):
        """Validate a complete optical measurement."""

        self.validate_wavelength(wavelength)
        self.validate_intensity(intensity)

        return True
