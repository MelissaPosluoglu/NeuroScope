# NeuroScope

![CI](https://github.com/MelissaPosluoglu/NeuroScope/actions/workflows/ci.yml/badge.svg)

An interactive Python toolkit for neural activity analysis and visualization using Pynapple.

## Overview

NeuroScope is a personal research software engineering project
developed to explore computational neuroscience through
scientific programming, data visualization, and reproducible
software development.

The application processes neurophysiological data stored
in the Neurodata Without Borders (NWB) format and provides
an interactive Streamlit dashboard.

## Features

- Neural spike train visualization
- Interactive raster plots with configurable time windows
- Mean firing rate calculation
- Comparison of neuronal activity during wakefulness and sleep
- Head-direction tuning curves
- Neuronal unit selection
- PNG figure export
- CSV firing rate export
- Modular Python package architecture
- Automated tests with Pytest
- Continuous integration using GitHub Actions

## Dashboard

## Dashboard

### Raster Plot

![Raster Plot](docs/images/raster_plot.png)

### Firing Rate Analysis

![Firing Rate Analysis](docs/images/firing_rate_comparison.png)

### Head-Direction Analysis

![Head-Direction Analysis](docs/images/head_direction_tuning.png)

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pynapple | Neurophysiological data analysis |
| NumPy | Numerical computations |
| Pandas | Tabular data processing |
| Matplotlib | Scientific visualization |
| Streamlit | Interactive dashboard |
| Pytest | Automated testing |
| GitHub Actions | Continuous integration |
| NWB | Neuroscience data format |

## Installation

Python 3.11 is recommended and tested.

Clone the repository:

```bash
git clone https://github.com/MelissaPosluoglu/NeuroScope.git
cd NeuroScope
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

Install NeuroScope:

```bash
python -m pip install .
```

## Example Dataset

NeuroScope currently supports the example dataset
`Mouse32-140822.nwb`, provided through the official
Pynapple head-direction analysis tutorial.

- Species: Mouse
- Recorded neuronal units: 49
- Recording duration: approximately 6.12 hours
- Behavioral epochs: wakefulness and sleep
- ADn neuronal units: 31

Download the example file from:

https://osf.io/download/jb2gd/

Place it in:

```text
data/raw/Mouse32-140822.nwb
```

Raw data are not included in this repository.

## Running the Dashboard

```bash
python -m streamlit run app.py
```

Open the application at:

http://localhost:8501

## Project Structure

```text
NeuroScope/
├── .github/workflows/
│   └── ci.yml
├── .streamlit/
│   └── config.toml
├── docs/images/
├── examples/
├── src/neuroscope/
│   ├── __init__.py
│   ├── analysis.py
│   ├── data_loader.py
│   └── visualization.py
├── tests/
├── app.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Software Testing

Install development dependencies:

```bash
python -m pip install -e ".[dev]"
```

Run the automated test suite:

```bash
python -m pytest -v
```

Tests cover behavioral epoch selection, raster extraction,
firing rate calculations, head-direction tuning curve
generation, and invalid input handling.

GitHub Actions runs the test suite on Windows and Ubuntu
using Python 3.11.

## Limitations

- The current implementation expects a specific NWB
  data structure, including neuronal units, behavioral
  epochs, and head-direction measurements.
- The dashboard currently uses a single example dataset.
- Comparisons are descriptive and do not establish
  statistical significance.
- This project is intended for educational and exploratory
  scientific software development.

## References and Acknowledgments

- Pynapple documentation:
  https://pynapple.org/

- Head-direction analysis tutorial:
  https://pynapple.org/examples/tutorial_HD_dataset.html

- Viejo et al. (2023).
  *Pynapple, a toolbox for data analysis in neuroscience.*
  eLife.
  https://doi.org/10.7554/eLife.85786

- Peyrache et al. (2015).
  *Internally organized mechanisms of the head direction sense.*
  Nature Neuroscience.
  https://doi.org/10.1038/nn.3968

- Related dataset: DANDI:000056.
  https://dandiarchive.org/dandiset/000056

NeuroScope is a personal learning project developed with
AI-assisted guidance and tested locally. It is not an
official Pynapple or Flatiron Institute project.

## License

NeuroScope source code is licensed under the MIT License.
External datasets and dependencies retain their respective
licenses.

## Author

Melissa Gül Posluoglu