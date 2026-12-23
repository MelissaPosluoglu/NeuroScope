from pathlib import Path

import numpy as np
import pynapple as nap
import matplotlib.pyplot as plt

# Load the neuroscience dataset
data_path = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "raw"
    / "Mouse32-140822.nwb"
)

data = nap.load_file(str(data_path))

spikes = data["units"]
head_direction = data["ry"]
epochs = data["epochs"]

# Select units from the anterodorsal thalamic nucleus
adn_spikes = spikes.getby_category("location")["adn"]

# Restrict analysis to wakefulness
wake_epochs = epochs[epochs.tags == "wake"]

# Compute direction-dependent firing rates
tuning_curves = nap.compute_tuning_curves(
    data=adn_spikes,
    features=head_direction,
    bins=60,
    epochs=wake_epochs,
    range=(0, 2 * np.pi),
    feature_names=["head_direction"]
)

print("\nTuning curves:")
print(tuning_curves)

# Select previously examined units
selected_units = [14, 18, 24]

angles = tuning_curves.coords["head_direction"].values

# Use a common radial scale for comparison
max_rate = float(
    tuning_curves.sel(unit=selected_units).max(skipna=True)
)

# Create polar plots
fig, axes = plt.subplots(
    1,
    len(selected_units),
    subplot_kw={"projection": "polar"},
    figsize=(13, 5)
)

for ax, unit in zip(axes, selected_units):

    rates = tuning_curves.sel(unit=unit).values

    # Close the circular curve
    closed_angles = np.append(
        angles,
        angles[0] + 2 * np.pi
    )

    closed_rates = np.append(rates, rates[0])

    ax.plot(closed_angles, closed_rates, color="teal")
    ax.fill(closed_angles, closed_rates, alpha=0.15)

    ax.set_ylim(0, max_rate * 1.1)
    ax.set_title(f"Unit {unit}")

    # Find the angular bin with the highest firing rate
    peak_index = np.nanargmax(rates)
    peak_angle = np.degrees(angles[peak_index])

    print(
        f"Unit {unit}: peak direction = "
        f"{peak_angle:.1f} degrees"
    )

fig.suptitle("Head-Direction Tuning Curves (Firing Rate in Hz)")

plt.tight_layout()
plt.show()