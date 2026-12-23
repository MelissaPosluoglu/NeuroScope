from pathlib import Path
from io import BytesIO

import matplotlib.pyplot as plt
import streamlit as st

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


# Page configuration
st.set_page_config(
    page_title="NeuroScope",
    page_icon="🧠",
    layout="wide"
)

DATA_PATH = (
    Path(__file__).resolve().parent
    / "data"
    / "raw"
    / "Mouse32-140822.nwb"
)


def display_figure(fig, filename):
    """Display a figure and provide a PNG download."""

    buffer = BytesIO()

    fig.savefig(
        buffer,
        format="png",
        dpi=200,
        bbox_inches="tight"
    )

    st.pyplot(fig)

    st.download_button(
        label="Download figure (PNG)",
        data=buffer.getvalue(),
        file_name=filename,
        mime="image/png"
    )

    plt.close(fig)


# Main header
st.title("NeuroScope")
st.caption("Neural Activity Analysis and Visualization")

# Sidebar navigation
st.sidebar.header("Analysis settings")

analysis_type = st.sidebar.radio(
    "Select analysis",
    [
        "Raster Plot",
        "Firing Rate Analysis",
        "Head-Direction Analysis"
    ]
)

st.sidebar.divider()

st.sidebar.caption("Dataset: Mouse32-140822")

st.sidebar.markdown(
    "[Dataset documentation]"
    "(https://pynapple.org/examples/tutorial_HD_dataset.html)"
)


try:

    with open_dataset(DATA_PATH) as data:

        spikes = data["units"]
        epochs = data["epochs"]

        # Dataset overview
        col1, col2, col3 = st.columns(3)

        col1.metric("Recorded units", len(spikes))

        recording_hours = (
            spikes.time_support.tot_length() / 3600
        )

        col2.metric(
            "Recording duration",
            f"{recording_hours:.2f} h"
        )

        col3.metric("Behavioral epochs", len(epochs))

        st.divider()

        # -----------------------------------------
        # Raster Plot
        # -----------------------------------------

        if analysis_type == "Raster Plot":

            st.subheader("Neural Activity Raster Plot")

            phase = st.sidebar.selectbox(
                "Behavioral phase",
                ["wake", "sleep"]
            )

            selected_epochs = select_epochs(
                epochs,
                phase
            ).intersect(spikes.time_support)

            intervals = list(
                zip(
                    selected_epochs.start,
                    selected_epochs.end
                )
            )

            interval_index = st.sidebar.selectbox(
                "Recording interval",
                range(len(intervals)),
                format_func=lambda i: f"Interval {i + 1}",
                key=f"interval_{phase}"
            )

            start, end = intervals[interval_index]

            max_duration = min(120, int(end - start))

            duration = st.sidebar.slider(
                "Window duration (seconds)",
                min_value=1,
                max_value=max_duration,
                value=min(30, max_duration)
            )

            max_offset = int(end - start - duration)

            if max_offset > 0:

                offset = st.sidebar.slider(
                    "Start offset (seconds)",
                    min_value=0,
                    max_value=max_offset,
                    value=0
                )

            else:
                offset = 0

            raster = extract_raster_data(
                spikes,
                float(start) + offset,
                duration
            )

            unit_ids = list(raster.keys())

            show_all = st.sidebar.checkbox(
                "Show all neuronal units",
                value=True
            )

            if not show_all:

                selected_units = st.sidebar.multiselect(
                    "Neuronal units",
                    options=unit_ids,
                    default=unit_ids[:10]
                )

                raster = {
                    unit: raster[unit]
                    for unit in selected_units
                }

            if not raster:

                st.info("Please select at least one unit.")

            else:

                st.write(
                    f"Phase: {phase} | "
                    f"Window: {duration} s | "
                    f"Units: {len(raster)}"
                )

                fig = plot_raster(raster, duration)

                display_figure(fig, "raster_plot.png")

        # -----------------------------------------
        # Firing Rate Analysis
        # -----------------------------------------

        elif analysis_type == "Firing Rate Analysis":

            st.subheader("Wake vs. Sleep Firing Rates")

            results = compare_firing_rates(
                spikes,
                epochs
            )

            unit_ids = results.index.tolist()

            show_all = st.sidebar.checkbox(
                "Show all neuronal units",
                value=True
            )

            if not show_all:

                selected_units = st.sidebar.multiselect(
                    "Neuronal units",
                    options=unit_ids,
                    default=unit_ids[:10]
                )

                results = results.loc[selected_units]

            if results.empty:

                st.info("Please select at least one unit.")

            else:

                fig = plot_firing_rate_comparison(results)

                display_figure(
                    fig,
                    "firing_rate_comparison.png"
                )

                st.subheader("Analysis results")

                st.dataframe(results.round(3))

                st.download_button(
                    label="Download results (CSV)",
                    data=results.to_csv().encode("utf-8"),
                    file_name="firing_rates.csv",
                    mime="text/csv"
                )

        # -----------------------------------------
        # Head-Direction Analysis
        # -----------------------------------------

        elif analysis_type == "Head-Direction Analysis":

            st.subheader("Head-Direction Tuning Curves")

            bins = st.sidebar.slider(
                "Angular bins",
                min_value=12,
                max_value=120,
                value=60,
                step=12
            )

            tuning = compute_head_direction_tuning(
                spikes,
                data["ry"],
                epochs,
                bins=bins
            )

            unit_ids = tuning.coords["unit"].values.tolist()

            default_units = [
                unit
                for unit in [14, 18, 24]
                if unit in unit_ids
            ]

            selected_units = st.sidebar.multiselect(
                "ADn neuronal units",
                options=unit_ids,
                default=default_units or unit_ids[:3],
                max_selections=4
            )

            if not selected_units:

                st.info("Please select at least one unit.")

            else:

                fig = plot_head_direction(
                    tuning,
                    selected_units
                )

                display_figure(
                    fig,
                    "head_direction_tuning.png"
                )

except (FileNotFoundError, ValueError, KeyError) as error:

    st.error(str(error))