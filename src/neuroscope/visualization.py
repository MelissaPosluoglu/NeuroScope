import numpy as np
import matplotlib.pyplot as plt


def plot_raster(raster_data, duration):
    """Create a raster plot from extracted spike timestamps."""

    if not raster_data:
        raise ValueError("No neuronal units selected.")

    unit_ids = list(raster_data.keys())
    positions = np.arange(len(unit_ids))

    fig, ax = plt.subplots(figsize=(12, 8))

    ax.eventplot(
        list(raster_data.values()),
        lineoffsets=positions,
        linelengths=0.8,
        linewidths=0.8,
        colors="#0d9488"
    )

    ax.set_xlim(0, duration)
    ax.set_ylim(-0.5, len(unit_ids) - 0.5)

    ax.set_yticks(positions)
    ax.set_yticklabels(unit_ids, fontsize=8)

    ax.set_xlabel("Time (seconds)")
    ax.set_ylabel("Neuronal unit ID")
    ax.set_title("Neural Activity Raster Plot")

    fig.tight_layout()

    return fig


def plot_firing_rate_comparison(results):
    """Visualize firing rates during wakefulness and sleep."""

    if results.empty:
        raise ValueError("No firing rate data available.")

    x = np.arange(len(results))
    width = 0.4

    fig, ax = plt.subplots(figsize=(14, 5))

    ax.bar(
        x - width / 2,
        results["wake_rate_hz"],
        width,
        label="Wake",
        color="#0d9488"
    )

    ax.bar(
        x + width / 2,
        results["sleep_rate_hz"],
        width,
        label="Sleep",
        color="#6366f1"
    )

    ax.set_xticks(x)
    ax.set_xticklabels(results.index, fontsize=8)

    ax.set_xlabel("Neuronal unit ID")
    ax.set_ylabel("Mean firing rate (Hz)")
    ax.set_title("Wake vs. Sleep Firing Rates")

    ax.grid(axis="y", alpha=0.15)
    ax.set_axisbelow(True)
    ax.legend()

    fig.tight_layout()

    return fig


def plot_head_direction(tuning_curves, unit_ids):
    """Create polar tuning curve plots for selected units."""

    unit_ids = list(unit_ids)

    if not unit_ids:
        raise ValueError("No neuronal units selected.")

    angles = tuning_curves.coords["head_direction"].values

    closed_angles = np.append(
        angles,
        angles[0] + 2 * np.pi
    )

    selected = tuning_curves.sel(unit=unit_ids)
    finite_rates = selected.values[
        np.isfinite(selected.values)
    ]

    if finite_rates.size == 0:
        raise ValueError("No valid tuning curve data available.")

    max_rate = max(float(finite_rates.max()), 1.0)

    fig, axes = plt.subplots(
        1,
        len(unit_ids),
        subplot_kw={"projection": "polar"},
        figsize=(4.5 * len(unit_ids), 5),
        squeeze=False
    )

    for ax, unit in zip(axes[0], unit_ids):

        rates = tuning_curves.sel(unit=unit).values
        closed_rates = np.append(rates, rates[0])

        ax.plot(
            closed_angles,
            closed_rates,
            color="#0d9488",
            linewidth=2
        )

        ax.fill(
            closed_angles,
            closed_rates,
            color="#0d9488",
            alpha=0.15
        )

        ax.set_ylim(0, max_rate * 1.1)
        ax.set_title(f"Unit {unit}")

    fig.suptitle("Head-Direction Tuning Curves (Hz)")
    fig.tight_layout()

    return fig