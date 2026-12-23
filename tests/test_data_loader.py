import pytest

from neuroscope.data_loader import open_dataset


def test_missing_dataset(tmp_path):

    missing_file = tmp_path / "missing.nwb"

    with pytest.raises(FileNotFoundError):

        with open_dataset(missing_file):
            pass


def test_invalid_file_extension(tmp_path):

    invalid_file = tmp_path / "dataset.txt"

    invalid_file.write_text("Test data")

    with pytest.raises(ValueError):

        with open_dataset(invalid_file):
            pass