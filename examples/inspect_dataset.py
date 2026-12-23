from pathlib import Path
import pynapple as nap

# Locate the neuroscience dataset
data_path = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "raw"
    / "Mouse32-140822.nwb"
)

# Load the NWB file
data = nap.load_file(str(data_path))

print("Dataset structure:")
print(data)

# Access recorded neuronal units
spikes = data["units"]

print("\nNumber of recorded units:", len(spikes))

print("\nNeuronal units:")
print(spikes)

# Display recording intervals
print("\nRecording intervals:")
print(spikes.time_support)

# Display behavioral epochs
print("\nBehavioral epochs:")
print(data["epochs"])