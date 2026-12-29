# Future Development — Basic Network Performance Analyzer

This document separates **current capabilities** from **future ideas**.

## Current Capabilities (Implemented)

- Rule-based high-latency detection (`>= 100 ms`) on in-memory Python data.
- Average calculation for latency, packet loss, and bandwidth.
- Input validation for empty datasets, missing keys, `None`, booleans, invalid strings, numeric strings, and non-finite floats (`NaN`, `inf`, `-inf`).
- Automated unit tests using `unittest`.

## Future Enhancements (Not Yet Implemented)

1. **External Data Loading (CSV / JSON):**
   - Store sample and real observations in `data/` and load them using Python's `csv` or `json` modules.
2. **Additional Threshold Rules:**
   - Flag high packet loss (e.g., `> 1%`) or low bandwidth (e.g., `< 50 Mbps`) alongside high latency.
3. **Data Visualization:**
   - Plot latency, packet loss, and bandwidth over time using `matplotlib` in `notebooks/` to spot trends visually.
4. **Statistical Anomaly Detection:**
   - Move from fixed thresholds to statistical baselines (mean ± standard deviation, z-scores, or IQR).
5. **Real Network Telemetry:**
   - Collect live metrics using `ping`, `iperf3`, SNMP, or streaming telemetry.
6. **Machine Learning (Later Projects):**
   - Apply unsupervised anomaly detection (e.g., Isolation Forest) once larger, multi-feature datasets are available.
