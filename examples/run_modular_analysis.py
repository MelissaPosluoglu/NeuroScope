from pathlib import Path

from neuroscope.data_loader import open_dataset
from neuroscope.analysis import (
    select_epochs,
    extract_raster_data,
    compare_firing_rates,
    compute_head_direction_tuning
)

data_path = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "raw"
    / "Mouse32-140822.nwb"
)

with open_dataset(data_path) as data:

    spikes = data["units"]
    epochs = data["epochs"]

    # Test raster data extraction
    wake = select_epochs(epochs, "wake")

    raster = extract_raster_data(
        spikes,
        start_time=float(wake.start[0]),
        duration=30.0
    )

    print("Raster analysis:")
    print("Number of units:", len(raster))

    # Test firing rate comparison
    rates = compare_firing_rates(spikes, epochs)

    print("\nFiring rate analysis:")
    print(rates.head().round(3))

    # Test head-direction analysis
    tuning = compute_head_direction_tuning(
        spikes,
        data["ry"],
        epochs
    )

    print("\nHead-direction analysis:")
    print("Tuning curve shape:", tuning.shape)

print("\nAll analyses completed successfully.")