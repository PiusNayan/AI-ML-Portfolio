# Technical Notes — Basic Network Performance Analyzer

## 1. Data Structures

- **Input:** A `list` of `dict` objects, where each dictionary represents a single network observation with optional keys `"time"`, `"latency"`, `"packet_loss"`, and `"bandwidth"`.
- **Accumulators:** Three `list[float]` collections (`latencies`, `packet_losses`, `bandwidth_values`) store validated measurements for averaging.

## 2. Data Extraction & Numeric Conversion

`_parse_metric(value)` handles type normalization:

1. **Reject `None` and `bool`:** `if value is None or isinstance(value, bool): return None`.
   - *Why:* In Python, `bool` is a subclass of `int` (`float(True) == 1.0`), so booleans must be explicitly excluded.
2. **Convert via `float(value)`:** Accepts `int`, `float`, and numeric strings like `"120"` or `"2.5"`. Catches `(ValueError, TypeError)` for invalid strings like `"unknown"`.
3. **Reject non-finite floats:** `if not math.isfinite(parsed): return None`.
   - *Why:* `float("nan")`, `float("inf")`, and `float("-inf")` are valid `float` objects in Python, but they corrupt `sum()` and averages (`nan` or `inf`).

## 3. Missing & Invalid Measurements

- **Missing keys or `None`:** Checked via `raw_value = record.get(key); if raw_value is None:`.
  - *Why:* Using `record.get(key)` avoids `KeyError`. Missing values are **never** replaced with `0`, because `0 ms` latency or `0%` packet loss would falsely improve the averages.
- **Invalid values:** If `raw_value` is not `None` but `_parse_metric(raw_value)` returns `None`, an `Invalid <metric> measurement (<value>) | Time: <time>` message is printed and the value is excluded.

## 4. Average Calculations

Each metric checks `if <list>:` before computing `sum(<list>) / len(<list>)`:
- *Why:* Prevents `ZeroDivisionError` when all records are missing or invalid for a specific metric.
- Results are rounded to 2 decimal places using `round(avg, 2)`.

## 5. High-Latency Threshold Detection

- **Rule:** `if parsed_latency is not None and parsed_latency >= 100:`
- *Why:* Comparing `parsed_latency` (a validated `float`) rather than `record.get("latency")` prevents `TypeError` when `latency` is `None` or a string like `"120"`.

## 6. Limitations

- **Static threshold:** `100 ms` is hardcoded and does not adapt to different link types (e.g., fiber vs. satellite).
- **In-memory data:** Observations are hardcoded in `src/analyzer.py` rather than loaded from CSV/JSON.
- **Anomaly detection vs. fault diagnosis:** Flagging high latency indicates *that* a problem occurred, not *why* (e.g., congestion, routing loop, or hardware fault).
