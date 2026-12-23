from pathlib import Path

import matplotlib.pyplot as plt

from neuroscope.data_loader import open_dataset

from neuroscope.analysis import (
    select_epochs,
    extract_raster_data,
    compare_firing_rates,
    compute_head_direction_tuning
)

from neuroscope.visualization import (
    plot_raster,
    plot_firing_rate_comparison,
    plot_head_direction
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

    # Raster plot
    wake = select_epochs(epochs, "wake")

    raster = extract_raster_data(
        spikes,
        start_time=float(wake.start[0]),
        duration=30.0
    )

    plot_raster(raster, duration=30.0)

    # Firing rate comparison
    rates = compare_firing_rates(spikes, epochs)

    plot_firing_rate_comparison(rates)

    # Head-direction tuning curves
    tuning = compute_head_direction_tuning(
        spikes,
        data["ry"],
        epochs
    )

    plot_head_direction(tuning, [14, 18, 24])

print("All visualizations generated successfully.")

plt.show()