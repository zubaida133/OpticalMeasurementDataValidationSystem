import pytest

from optical_validator.data_parser import OpticalDataParser
from optical_validator.validator import InvalidMeasurementError


def test_parse_valid_row():
    parser = OpticalDataParser()

    result = parser.parse_row({"wavelength": "550", "intensity": "0.8"})

    assert result is not None


@pytest.mark.parametrize(
    "row",
    [
        {"wavelength": "abc", "intensity": "0.8"},
        {"wavelength": "550", "intensity": ""},
        {"wavelength": "200", "intensity": "0.5"},
        {"wavelength": "550", "intensity": "-0.5"},
    ],
)
def test_parse_invalid_row(row):
    parser = OpticalDataParser()

    with pytest.raises(InvalidMeasurementError):
        parser.parse_row(row)


def test_parse_csv(tmp_path):
    file_path = tmp_path / "measurements.csv"

    file_path.write_text(
        "wavelength,intensity\n550,0.8\n600,0.5\n200,0.4\n",
        encoding="utf-8",
    )

    parser = OpticalDataParser()
    result = parser.parse_csv(file_path)

    assert len(result["valid"]) == 2
    assert len(result["invalid"]) == 1
