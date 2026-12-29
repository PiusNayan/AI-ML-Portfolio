"""Basic rule-based network performance analyzer."""

import math

network_data = [
    {"time": "08:00", "latency": 20, "packet_loss": 0.0, "bandwidth": 85},
    {"time": "08:05", "latency": 25, "packet_loss": 0.2, "bandwidth": 80},
    {"time": "08:10", "latency": 120, "packet_loss": 5.0, "bandwidth": 45},
    {"time": "08:15", "latency": 30, "packet_loss": 0.0, "bandwidth": 82},
    {"time": "08:20", "latency": 150, "packet_loss": 8.0, "bandwidth": 35},
]


def _parse_metric(value):
    """Convert a finite numeric or numeric-string metric to float, or return None."""
    # Reject None and booleans (bool is a subclass of int in Python, so float(True) == 1.0)
    if value is None or isinstance(value, bool):
        return None
    try:
        parsed = float(value)
    except (ValueError, TypeError):
        return None
    # Reject NaN, +inf, and -inf so they cannot corrupt averages
    if not math.isfinite(parsed):
        return None
    return parsed


def network_summary(network_data):
    """Print high-latency alerts (>= 100 ms) and average network metrics."""
    # Guard against an empty dataset to avoid dividing by zero later
    if not network_data:
        print("No network data available.")
        return

    # Separate lists per metric so a missing value in one metric does not affect others
    latencies = []
    packet_losses = []
    bandwidth_values = []

    metrics = [
        ("latency", latencies),
        ("packet_loss", packet_losses),
        ("bandwidth", bandwidth_values),
    ]

    for record in network_data:
        measurement_time = record.get("time", "unknown")
        parsed_latency = None

        for key, values in metrics:
            raw_value = record.get(key)
            # Never replace missing values with 0, as that would skew averages
            if raw_value is None:
                print(f"Missing {key} measurement | Time: {measurement_time}")
                continue

            parsed_value = _parse_metric(raw_value)
            if parsed_value is None:
                print(f"Invalid {key} measurement ({raw_value!r}) | Time: {measurement_time}")
                continue

            values.append(parsed_value)
            if key == "latency":
                parsed_latency = parsed_value

        # Flag high latency using the validated float so numeric strings work safely
        if parsed_latency is not None and parsed_latency >= 100:
            print(
                "High latency detected!",
                "| Time:",
                measurement_time,
                "| Latency:",
                record.get("latency"),
                "ms",
            )

    if latencies:
        average_latency = sum(latencies) / len(latencies)
        print("\nAverage Latency: ", round(average_latency, 2), "ms")
    else:
        print("\nAverage Latency: No data available.")

    if packet_losses:
        average_packet_loss = sum(packet_losses) / len(packet_losses)
        print("Average Packet Loss: ", round(average_packet_loss, 2), "%")
    else:
        print("Average Packet Loss: No data available.")

    if bandwidth_values:
        average_bandwidth = sum(bandwidth_values) / len(bandwidth_values)
        print("Average Bandwidth: ", round(average_bandwidth, 2), "Mbps")
    else:
        print("Average Bandwidth: No data available.")


if __name__ == "__main__":
    network_summary(network_data)
