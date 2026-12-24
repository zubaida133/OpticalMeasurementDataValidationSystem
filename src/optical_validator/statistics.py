"""Statistical analysis of optical measurement data."""

import math


class MeasurementStatistics:
    """Calculate statistics for valid optical measurements."""

    def calculate_statistics(self, measurements):
        """Calculate wavelength and intensity statistics."""

        if not measurements:
            raise ValueError("No valid measurements available")

        wavelengths = [item["wavelength"] for item in measurements]

        intensities = [item["intensity"] for item in measurements]

        mean_intensity = sum(intensities) / len(intensities)

        variance = sum((value - mean_intensity) ** 2 for value in intensities) / len(
            intensities
        )

        return {
            "count": len(measurements),
            "mean_wavelength": sum(wavelengths) / len(wavelengths),
            "min_wavelength": min(wavelengths),
            "max_wavelength": max(wavelengths),
            "mean_intensity": mean_intensity,
            "min_intensity": min(intensities),
            "max_intensity": max(intensities),
            "std_intensity": math.sqrt(variance),
        }

    def calculate_success_rate(self, valid_count, invalid_count):
        """Calculate the percentage of valid measurements."""

        if valid_count < 0 or invalid_count < 0:
            raise ValueError("Counts cannot be negative")

        total = valid_count + invalid_count

        if total == 0:
            return 0.0

        return (valid_count / total) * 100
