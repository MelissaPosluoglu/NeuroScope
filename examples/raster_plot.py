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
epochs = data["epochs"]

# Select the wake epoch
wake_epochs = epochs[epochs.tags == "wake"]

start_time = float(wake_epochs.start[0])
duration = 30.0

# Define a 30-second observation window
time_window = nap.IntervalSet(
    start=start_time,
    end=start_time + duration
)

# Restrict neural activity to the selected window
restricted_spikes = spikes.restrict(time_window)

# Extract timestamps for each neuronal unit
unit_ids = list(restricted_spikes.keys())

spike_times = [
    np.asarray(restricted_spikes[unit].index) - start_time
    for unit in unit_ids
]

# Create the raster plot
fig, ax = plt.subplots(figsize=(12, 9))

ax.eventplot(
    spike_times,
    lineoffsets=np.arange(len(unit_ids)),
    linelengths=0.8,
    linewidths=0.8,
    colors="teal"
)

ax.set_xlim(0, duration)
ax.set_ylim(-0.5, len(unit_ids) - 0.5)

ax.set_yticks(np.arange(len(unit_ids)))
ax.set_yticklabels(unit_ids, fontsize=8)

ax.set_xlabel("Time within selected window (seconds)")
ax.set_ylabel("Neuronal unit ID")
ax.set_title("Neural Activity During Wakefulness")

plt.tight_layout()
plt.show()