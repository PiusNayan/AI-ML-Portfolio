# Testing and Results — Basic Network Performance Analyzer

## 1. How to Run the Tests

From the project root (`01_Basic_Network_Performance_Analyzer/`):

```bash
python -m unittest discover -s tests -v
```

## 2. Unit Tests Overview

All tests live in `tests/test_analyzer.py` and use Python's built-in `unittest` module with `contextlib.redirect_stdout` to capture printed output.

| Test Method | What It Checks | Why It Is Necessary |
| :--- | :--- | :--- |
| `test_normal_network_measurements` | 5-record dataset averages (`69.0 ms`, `2.64 %`, `65.4 Mbps`) | Confirms baseline arithmetic is accurate. |
| `test_high_latency_detection_at_and_above_100ms` | Flags `100 ms` and `120 ms`; ignores `99 ms` | Verifies the `>= 100` boundary condition. |
| `test_empty_dataset` | `network_summary([])` prints `No network data available.` | Prevents `ZeroDivisionError` on empty input. |
| `test_missing_metric_keys` | Records missing `bandwidth` or `latency` keys | Ensures missing keys are reported, not zero-filled. |
| `test_none_metric_values` | Record with `None` for all metrics | Ensures `None` is handled safely and averages report `No data available.`. |
| `test_invalid_numeric_strings` | `"unknown"` and `"N/A"` values | Ensures invalid strings are reported and excluded from averages. |
| `test_numeric_strings` | `"120"`, `"2.5"`, `"75"` | Confirms numeric strings are parsed and included in averages/alerts. |
| `test_non_finite_floats_rejected` | `NaN`, `inf`, `-inf` values | Confirms non-finite floats are rejected via `math.isfinite()`. |

## 3. Actual Test Results

Executed: `python -m unittest discover -s Projects\01_Basic_Network_Performance_Analyzer\tests -v`

```text
test_empty_dataset (test_analyzer.TestNetworkSummary.test_empty_dataset) ... ok
test_high_latency_detection_at_and_above_100ms (test_analyzer.TestNetworkSummary.test_high_latency_detection_at_and_above_100ms) ... ok
test_invalid_numeric_strings (test_analyzer.TestNetworkSummary.test_invalid_numeric_strings) ... ok
test_missing_metric_keys (test_analyzer.TestNetworkSummary.test_missing_metric_keys) ... ok
test_non_finite_floats_rejected (test_analyzer.TestNetworkSummary.test_non_finite_floats_rejected) ... ok
test_none_metric_values (test_analyzer.TestNetworkSummary.test_none_metric_values) ... ok
test_normal_network_measurements (test_analyzer.TestNetworkSummary.test_normal_network_measurements) ... ok
test_numeric_strings (test_analyzer.TestNetworkSummary.test_numeric_strings) ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.001s

OK
```

- **Passed:** 8
- **Failed:** 0

## 4. Expected Application Output

Executed: `python Projects\01_Basic_Network_Performance_Analyzer\src\analyzer.py`

```text
High latency detected! | Time: 08:10 | Latency: 120 ms
High latency detected! | Time: 08:20 | Latency: 150 ms

Average Latency:  69.0 ms
Average Packet Loss:  2.64 %
Average Bandwidth:  65.4 Mbps
```

## 5. What These Tests Prove (and Do Not Prove)

- **Proven:** `network_summary()` handles normal data, boundary latency (`100 ms`), empty lists, missing keys, `None`, numeric strings, invalid strings, and non-finite floats without crashing or corrupting averages.
- **Not Proven:** File I/O (CSV/JSON), large-scale performance, or live network telemetry—none of which are implemented in this introductory version.
