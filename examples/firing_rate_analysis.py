from pathlib import Path

import numpy as np
import pandas as pd
import pynapple as nap
import matplotlib.pyplot as plt


def calculate_firing_rates(spikes, epoch):
    """Calculate mean firing rates within a behavioral epoch."""

    # Use only the recorded observation period
    epoch = nap.IntervalSet(
        start=epoch.start,
        end=epoch.end
    ).intersect(spikes.time_support)

    duration = epoch.tot_length()

    if duration <= 0:
        raise ValueError("Observation duration must be positive.")

    # Restrict spikes to the selected epoch
    restricted = spikes.restrict(epoch)

    # Calculate firing rates for each unit
    rates = {
        unit: len(restricted[unit]) / duration
        for unit in restricted.keys()
    }

    return pd.Series(rates, name="firing_rate_hz")


# Load the dataset
data_path = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "raw"
    / "Mouse32-140822.nwb"
)

data = nap.load_file(str(data_path))

spikes = data["units"]
epochs = data["epochs"]

# Select behavioral epochs
wake_epochs = epochs[epochs.tags == "wake"]
sleep_epochs = epochs[epochs.tags == "sleep"]

# Calculate firing rates
wake_rates = calculate_firing_rates(spikes, wake_epochs)
sleep_rates = calculate_firing_rates(spikes, sleep_epochs)

# Create a comparison table
results = pd.DataFrame({
    "wake_rate_hz": wake_rates,
    "sleep_rate_hz": sleep_rates
})

results.index.name = "unit_id"

results["difference_hz"] = (
    results["wake_rate_hz"] - results["sleep_rate_hz"]
)

print("\nFiring rate comparison:")
print(results.round(3))

# Display units with the largest increase during wakefulness
print("\nLargest wake - sleep differences:")
print(
    results.sort_values(
        "difference_hz",
        ascending=False
    ).head(5).round(3)
)

# Visualize firing rates
x = np.arange(len(results))
width = 0.4

fig, ax = plt.subplots(figsize=(16, 6))

ax.bar(
    x - width / 2,
    results["wake_rate_hz"],
    width,
    label="Wake",
    color="teal"
)

ax.bar(
    x + width / 2,
    results["sleep_rate_hz"],
    width,
    label="Sleep",
    color="slateblue"
)

ax.set_xticks(x)
ax.set_xticklabels(results.index, fontsize=8)
ax.set_xlabel("Neuronal unit ID")
ax.set_ylabel("Mean firing rate (Hz)")
ax.set_title("Neuronal Firing Rates: Wake vs. Sleep")
ax.legend()

plt.tight_layout()
plt.show()