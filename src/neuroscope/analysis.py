import numpy as np
import pandas as pd
import pynapple as nap


def select_epochs(epochs, label):
    """Select behavioral epochs by their label."""

    selected = epochs[epochs.tags == label]

    if len(selected) == 0:
        raise ValueError(f"No epochs found for: {label}")

    return nap.IntervalSet(
        start=selected.start,
        end=selected.end
    )


def extract_raster_data(spikes, start_time, duration):
    """Extract relative spike timestamps within a time window."""

    if not np.isfinite(start_time):
        raise ValueError("Start time must be finite.")

    if not np.isfinite(duration) or duration <= 0:
        raise ValueError("Duration must be positive and finite.")

    window = nap.IntervalSet(
        start=start_time,
        end=start_time + duration
    )

    # Ensure the requested window is covered by the recording
    overlap = window.intersect(spikes.time_support)

    if not np.isclose(
        overlap.tot_length(),
        duration,
        rtol=0,
        atol=1e-6
    ):
        raise ValueError("Time window exceeds recording coverage.")

    restricted = spikes.restrict(window)

    return {
        unit: np.asarray(restricted[unit].index) - start_time
        for unit in restricted.keys()
    }


def calculate_firing_rates(spikes, epoch):
    """Calculate mean firing rates within an epoch."""

    epoch = nap.IntervalSet(
        start=epoch.start,
        end=epoch.end
    ).intersect(spikes.time_support)

    duration = epoch.tot_length()

    if duration <= 0:
        raise ValueError("Observation duration must be positive.")

    restricted = spikes.restrict(epoch)

    return pd.Series(
        {
            unit: len(restricted[unit]) / duration
            for unit in restricted.keys()
        },
        name="firing_rate_hz"
    )


def compare_firing_rates(spikes, epochs):
    """Compare neuronal firing rates during wake and sleep."""

    wake = select_epochs(epochs, "wake")
    sleep = select_epochs(epochs, "sleep")

    results = pd.DataFrame({
        "wake_rate_hz": calculate_firing_rates(spikes, wake),
        "sleep_rate_hz": calculate_firing_rates(spikes, sleep)
    })

    results.index.name = "unit_id"

    results["difference_hz"] = (
        results["wake_rate_hz"] - results["sleep_rate_hz"]
    )

    return results


def compute_head_direction_tuning(
    spikes,
    head_direction,
    epochs,
    bins=60
):
    """Compute head-direction tuning curves for ADn units."""

    if not isinstance(bins, int) or bins < 4:
        raise ValueError("At least four angular bins are required.")

    groups = spikes.getby_category("location")

    if "adn" not in groups:
        raise ValueError("No ADn units found in the dataset.")

    adn_spikes = groups["adn"]
    wake = select_epochs(epochs, "wake")

    return nap.compute_tuning_curves(
        data=adn_spikes,
        features=head_direction,
        bins=bins,
        epochs=wake,
        range=(0, 2 * np.pi),
        feature_names=["head_direction"]
    )