# 01 — Basic Network Performance Analyzer

An introductory, **rule-based** Python network performance analysis tool built as the first project in the **AI-ML-Portfolio** (focused on Network Engineering, monitoring, and automation).

> **Note:** This project uses deterministic, threshold-based rules (`latency >= 100 ms`), **not** a trained machine-learning model.

## Problem Statement

Network engineers monitor latency, packet loss, and bandwidth to assess link health. Manually inspecting raw observations does not scale, so automating basic summary statistics and threshold alerts helps surface potential performance degradation quickly.

## Objectives

- Structure a clean, modular Python project with source code, tests, notebooks, and documentation.
- Represent network observations using Python lists and dictionaries.
- Calculate average latency, packet loss, and bandwidth.
- Detect high-latency events (`>= 100 ms`) using rule-based logic.
- Validate inputs safely (empty datasets, missing keys, `None`, invalid strings, numeric strings, and non-finite floats).

## Technologies Used

- **Python 3** (standard library only: `math`, `unittest`, `io`, `contextlib`)

## Features

- **Rule-Based High-Latency Alerts:** Flags observations with latency `>= 100 ms`.
- **Metric Summaries:** Computes average latency (ms), packet loss (%), and bandwidth (Mbps).
- **Robust Input Validation:** Handles empty datasets, missing keys, `None`, booleans, invalid strings (e.g., `"unknown"`), numeric strings (e.g., `"120"`), and non-finite floats (`NaN`, `inf`, `-inf`) without zero-filling missing data.
- **Automated Unit Tests:** 8 unit tests covering normal and edge-case inputs.

## Project Structure

```text
01_Basic_Network_Performance_Analyzer/
├── .gitignore
├── README.md
├── data/                                        # Reserved for future datasets
├── docs/
│   ├── PROJECT_WALKTHROUGH.md                   # Beginner-friendly step-by-step guide
│   ├── TECHNICAL_NOTES.md                       # Implementation & validation details
│   ├── TESTING_AND_RESULTS.md                   # Test suite & verified outputs
│   ├── LEARNING_AND_INTERVIEW_GUIDE.md          # Q&A for review & interviews
│   └── FUTURE_DEVELOPMENT.md                    # Roadmap from rules to ML
├── notebooks/
│   └── Network Performance Data Explorer.ipynb  # Exploratory notebook
├── src/
│   └── analyzer.py                              # Main analyzer module
└── tests/
    └── test_analyzer.py                         # Unit tests (unittest)
```

## How to Run

From the project root (`01_Basic_Network_Performance_Analyzer/`):

```bash
python src/analyzer.py
```

## How to Run Tests

From the project root (`01_Basic_Network_Performance_Analyzer/`):

```bash
python -m unittest discover -s tests -v
```

## Example Output

```text
High latency detected! | Time: 08:10 | Latency: 120 ms
High latency detected! | Time: 08:20 | Latency: 150 ms

Average Latency:  69.0 ms
Average Packet Loss:  2.64 %
Average Bandwidth:  65.4 Mbps
```

## Technical Limitations

- Uses a small, in-memory illustrative dataset rather than live network telemetry or external CSV/JSON files.
- Relies on a fixed `100 ms` threshold rather than adaptive or statistical/ML-based anomaly detection.
- Flags symptoms (high latency) rather than diagnosing root causes.

## Documentation

- [Project Walkthrough](docs/PROJECT_WALKTHROUGH.md)
- [Technical Notes](docs/TECHNICAL_NOTES.md)
- [Testing and Results](docs/TESTING_AND_RESULTS.md)
- [Learning and Interview Guide](docs/LEARNING_AND_INTERVIEW_GUIDE.md)
- [Future Development](docs/FUTURE_DEVELOPMENT.md)
