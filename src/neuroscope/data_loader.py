from contextlib import contextmanager
from pathlib import Path

import pynapple as nap


@contextmanager
def open_dataset(file_path: str | Path):
    """Open and validate a supported neuroscience dataset."""

    path = Path(file_path)

    if not path.is_file():
        raise FileNotFoundError(
            f"Dataset not found: {path}"
        )

    if path.suffix.lower() != ".nwb":
        raise ValueError(
            "Only NWB files are supported."
        )

    dataset = nap.load_file(str(path))

    try:
        # Validate the expected dataset structure
        required_keys = {"units", "epochs", "ry"}
        missing_keys = required_keys - set(dataset.keys())

        if missing_keys:
            raise ValueError(
                f"Missing required data: {sorted(missing_keys)}"
            )

        yield dataset

    finally:
        dataset.close()