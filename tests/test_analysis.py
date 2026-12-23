import numpy as np
import pynapple as nap
import pytest

from neuroscope.analysis import (
    select_epochs,
    extract_raster_data,
    calculate_firing_rates,
    compare_firing_rates,
    compute_head_direction_tuning
)


@pytest.fixture
def sample_data():
    """Create reproducible synthetic neuroscience data."""

    recording = nap.IntervalSet(start=0, end=10)

    spikes = nap.TsGroup(
        {
            0: nap.Ts(
                t=[0.5, 1.5, 2.5, 3.5, 5.5, 8.5],
                time_support=recording
            ),
            1: nap.Ts(
                t=[0.25, 5.2, 5.4, 6.2, 8.2, 9.2, 9.4],
                time_support=recording
            )
        },
        time_support=recording,
        metadata={
            "location": ["adn", "thalamus"]
        }
    )

    epochs = nap.IntervalSet(
        start=[0, 5, 8],
        end=[4, 7, 10],
        metadata={
            "tags": ["wake", "sleep", "sleep"]
        }
    )

    return spikes, epochs


def test_select_epochs(sample_data):

    _, epochs = sample_data

    sleep = select_epochs(epochs, "sleep")

    assert len(sleep) == 2
    assert sleep.tot_length() == pytest.approx(4.0)


def test_select_invalid_epoch(sample_data):

    _, epochs = sample_data

    with pytest.raises(ValueError):
        select_epochs(epochs, "invalid")


def test_extract_raster_data(sample_data):

    spikes, _ = sample_data

    result = extract_raster_data(
        spikes,
        start_time=1.0,
        duration=2.0
    )

    np.testing.assert_allclose(
        result[0],
        [0.5, 1.5]
    )

    assert len(result[1]) == 0


def test_invalid_raster_duration(sample_data):

    spikes, _ = sample_data

    with pytest.raises(ValueError):
        extract_raster_data(spikes, 0, -1)


def test_raster_outside_recording(sample_data):

    spikes, _ = sample_data

    with pytest.raises(ValueError):
        extract_raster_data(spikes, 9, 5)


def test_firing_rate_calculation(sample_data):

    spikes, epochs = sample_data

    wake = select_epochs(epochs, "wake")

    rates = calculate_firing_rates(spikes, wake)

    assert rates[0] == pytest.approx(1.0)
    assert rates[1] == pytest.approx(0.25)


def test_firing_rate_comparison(sample_data):

    spikes, epochs = sample_data

    results = compare_firing_rates(spikes, epochs)

    assert results.loc[0, "wake_rate_hz"] == pytest.approx(1.0)
    assert results.loc[0, "sleep_rate_hz"] == pytest.approx(0.5)
    assert results.loc[0, "difference_hz"] == pytest.approx(0.5)

    assert results.loc[1, "sleep_rate_hz"] == pytest.approx(1.5)


def test_head_direction_tuning(sample_data):

    spikes, epochs = sample_data

    timestamps = np.arange(0, 10, 0.01)

    directions = nap.Tsd(
        t=timestamps,
        d=np.mod(timestamps * 2 * np.pi, 2 * np.pi),
        time_support=spikes.time_support
    )

    tuning = compute_head_direction_tuning(
        spikes,
        directions,
        epochs,
        bins=12
    )

    assert tuning.shape == (1, 12)
    assert tuning.coords["unit"].values.tolist() == [0]
    assert np.isfinite(tuning.values).any()