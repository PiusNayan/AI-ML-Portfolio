# Project Walkthrough — Basic Network Performance Analyzer

## 1. What This Project Does

The **Basic Network Performance Analyzer** is an introductory, **rule-based** Python tool that reads a small set of network measurements, flags high-latency events (`>= 100 ms`), and calculates average latency, packet loss, and bandwidth.

It is **not** a trained machine-learning model. Instead, it uses deterministic Python rules (`if` statements, loops, and basic arithmetic) to summarize network health.

## 2. The Problem It Solves

Network engineers monitor metrics such as latency, packet loss, and bandwidth to spot link degradation. Checking raw logs by hand is slow and error-prone. Even a simple script that summarizes averages and flags threshold breaches helps engineers quickly see when a link needs attention.

## 3. How Network Performance Analysis Works

In this project, each observation represents a snapshot of a network link at a given time:

- **Latency (ms):** Round-trip delay in milliseconds. Higher latency means slower responses (e.g., `120 ms` or `150 ms` indicates congestion or routing issues).
- **Packet Loss (%):** Percentage of packets that failed to reach their destination. Even small packet loss (e.g., `5.0%` or `8.0%`) degrades voice, video, and TCP throughput.
- **Bandwidth (Mbps):** Measured throughput in megabits per second. Drops in bandwidth (e.g., from `85 Mbps` down to `35 Mbps`) often accompany high latency and packet loss.

## 4. The Dataset

The built-in `network_data` list in `src/analyzer.py` contains five illustrative observations:

```python
network_data = [
    {"time": "08:00", "latency": 20, "packet_loss": 0.0, "bandwidth": 85},
    {"time": "08:05", "latency": 25, "packet_loss": 0.2, "bandwidth": 80},
    {"time": "08:10", "latency": 120, "packet_loss": 5.0, "bandwidth": 45},
    {"time": "08:15", "latency": 30, "packet_loss": 0.0, "bandwidth": 82},
    {"time": "08:20", "latency": 150, "packet_loss": 8.0, "bandwidth": 35},
]
```

Each dictionary represents one measurement record.

## 5. Project Architecture

```text
01_Basic_Network_Performance_Analyzer/
├── .gitignore
├── README.md
├── data/                                   # Reserved for future CSV/JSON datasets
├── docs/                                   # Technical & learning documentation
├── notebooks/
│   └── Network Performance Data Explorer.ipynb  # Original exploratory notebook
├── src/
│   └── analyzer.py                         # Main rule-based analyzer script
└── tests/
    └── test_analyzer.py                    # Unit tests (unittest)
```

- `notebooks/Network Performance Data Explorer.ipynb` was where the logic was first explored step by step.
- `src/analyzer.py` packages that logic into a reusable, validated Python module.
- `tests/test_analyzer.py` verifies `network_summary()` against normal and edge-case inputs.

## 6. Step-by-Step Execution

When you run `python src/analyzer.py`:

1. The `if __name__ == "__main__":` guard calls `network_summary(network_data)`.
2. `network_summary()` checks `if not network_data:` to handle empty datasets safely.
3. It initializes three empty lists: `latencies`, `packet_losses`, and `bandwidth_values`.
4. For each `record` in `network_data`:
   - It reads `measurement_time = record.get("time", "unknown")`.
   - It loops through `("latency", latencies)`, `("packet_loss", packet_losses)`, and `("bandwidth", bandwidth_values)`.
   - Missing or `None` values are reported (`Missing <metric> measurement | Time: <time>`).
   - Present values are validated by `_parse_metric(raw_value)`. Invalid values (e.g., `"unknown"`, `NaN`, `inf`) are reported (`Invalid <metric> measurement ...`) and skipped.
   - Valid values are appended to their respective list.
   - If `parsed_latency >= 100`, it prints a high-latency alert.
5. After the loop, it computes and prints the average for each metric that has at least one valid value (or prints `No data available.` if empty).

## 7. Key Functions & Python Concepts Used

- **`_parse_metric(value)`**: Safely converts numbers and numeric strings (like `"120"`) to `float`, while rejecting `None`, `bool`, non-numeric strings, and non-finite floats (`NaN`, `inf`, `-inf`) using `math.isfinite()`.
- **`network_summary(network_data)`**: Orchestrates validation, alerting, and summary printing.
- **Python concepts:** Lists, dictionaries, `.get()` with defaults, `for` loops, `if/elif/else` conditionals, `try/except` error handling, `sum()`, `len()`, `round()`, and `if __name__ == "__main__":`.
