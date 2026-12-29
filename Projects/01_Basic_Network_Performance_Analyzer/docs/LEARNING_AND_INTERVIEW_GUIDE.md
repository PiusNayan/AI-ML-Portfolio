# Learning and Interview Guide — Basic Network Performance Analyzer

## 1. Beginner Questions

**Q1: Why is this project called "rule-based" instead of "machine learning"?**
- Because it uses a fixed, human-written rule (`latency >= 100`) rather than learning patterns or thresholds from historical training data.

**Q2: Why use a list of dictionaries for `network_data`?**
- A `list` preserves the chronological order of observations, while each `dict` labels values by name (`"latency"`, `"packet_loss"`, `"bandwidth"`), making the code readable and self-documenting.

## 2. Intermediate Python Questions

**Q3: Why does `network_summary()` use `record.get("latency")` instead of `record["latency"]`?**
- `record["latency"]` raises a `KeyError` if `"latency"` is missing. `record.get("latency")` returns `None` instead, allowing the function to report the missing metric and continue.

**Q4: Why does `_parse_metric()` explicitly check `isinstance(value, bool)`?**
- In Python, `bool` is a subclass of `int`, so `float(True)` evaluates to `1.0` and `float(False)` evaluates to `0.0`. Rejecting booleans prevents accidental numeric conversion.

**Q5: Why is `math.isfinite()` needed if `float()` already succeeded?**
- `float("nan")`, `float("inf")`, and `float("-inf")` are valid `float` values in Python, but including them in `sum()` would turn the entire average into `nan` or `inf`.

## 3. Network Engineering Questions

**Q6: Why do high latency, packet loss, and low bandwidth often appear together?**
- In the sample data (`08:10` and `08:20`), latency spikes (`120 ms`, `150 ms`) coincide with packet loss (`5.0%`, `8.0%`) and bandwidth drops (`45 Mbps`, `35 Mbps`). This pattern is typical of link congestion: queues fill up (increasing latency), packets are dropped (increasing loss), and TCP reduces its sending rate (lowering bandwidth).

**Q7: What is the difference between anomaly detection and fault diagnosis?**
- **Anomaly detection** flags *when* a metric looks unusual (e.g., `latency >= 100 ms`). **Fault diagnosis** determines *why* it happened (e.g., interface errors, BGP flap, orISP congestion).

## 4. Challenging Interview Questions

**Q8: If a record is missing `latency`, why not replace it with `0` so the list lengths stay equal?**
- Replacing missing latency with `0 ms` would artificially lower the average latency and hide real performance issues. Keeping separate lists per metric ensures each average reflects only valid measurements.

**Q9: How would this project evolve toward Machine Learning?**
1. **Data ingestion:** Load larger historical datasets from CSV/JSON.
2. **Statistical baselines:** Replace the fixed `100 ms` rule with rolling averages, standard deviations (z-scores), or IQR.
3. **Unsupervised ML:** Use models like Isolation Forest or One-Class SVM on multi-metric features (`latency`, `packet_loss`, `bandwidth`) to detect multivariate anomalies.
