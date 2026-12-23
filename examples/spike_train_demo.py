import pynapple as nap
import matplotlib.pyplot as plt

# Define the recording duration in seconds
duration = 5.0

# Define simulated neural spike timestamps
spike_times = [0.2, 0.8, 1.3, 1.5, 2.1, 3.8, 4.2, 4.7]

# Define the observation interval
recording = nap.IntervalSet(start=0, end=duration)

# Create a Pynapple spike train
spikes = nap.Ts(t=spike_times, time_support=recording)

# Calculate the mean firing rate
firing_rate = len(spikes) / duration

print(f"Number of spikes: {len(spikes)}")
print(f"Mean firing rate: {firing_rate:.2f} Hz")

# Visualize the spike train
fig, ax = plt.subplots(figsize=(10, 3))

ax.eventplot(spikes.index, colors="teal")
ax.set_xlim(0, duration)
ax.set_xlabel("Time (seconds)")
ax.set_yticks([])
ax.set_title("Simulated Neural Spike Train")

plt.tight_layout()
plt.show()