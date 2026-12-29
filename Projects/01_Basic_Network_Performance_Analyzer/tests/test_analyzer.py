"""Unit tests for src/analyzer.py."""

import io
import os
import sys
import unittest
from contextlib import redirect_stdout

sys.path.insert(
    0,
    os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")),
)

from analyzer import network_summary


def capture_summary(data):
    """Run network_summary(data) and return captured stdout."""
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        network_summary(data)
    return buffer.getvalue()


class TestNetworkSummary(unittest.TestCase):
    """Tests for network_summary()."""

    def test_normal_network_measurements(self):
        data = [
            {"time": "08:00", "latency": 20, "packet_loss": 0.0, "bandwidth": 85},
            {"time": "08:05", "latency": 25, "packet_loss": 0.2, "bandwidth": 80},
            {"time": "08:10", "latency": 120, "packet_loss": 5.0, "bandwidth": 45},
            {"time": "08:15", "latency": 30, "packet_loss": 0.0, "bandwidth": 82},
            {"time": "08:20", "latency": 150, "packet_loss": 8.0, "bandwidth": 35},
        ]
        output = capture_summary(data)
        self.assertIn("Average Latency:  69.0 ms", output)
        self.assertIn("Average Packet Loss:  2.64 %", output)
        self.assertIn("Average Bandwidth:  65.4 Mbps", output)

    def test_high_latency_detection_at_and_above_100ms(self):
        data = [
            {"time": "10:00", "latency": 100, "packet_loss": 0.0, "bandwidth": 80},
            {"time": "10:05", "latency": 120, "packet_loss": 1.0, "bandwidth": 60},
            {"time": "10:10", "latency": 99, "packet_loss": 0.0, "bandwidth": 90},
        ]
        output = capture_summary(data)
        self.assertIn("High latency detected! | Time: 10:00 | Latency: 100 ms", output)
        self.assertIn("High latency detected! | Time: 10:05 | Latency: 120 ms", output)
        self.assertNotIn("Time: 10:10", output)

    def test_empty_dataset(self):
        output = capture_summary([])
        self.assertEqual(output.strip(), "No network data available.")

    def test_missing_metric_keys(self):
        data = [
            {"time": "09:00", "latency": 40, "packet_loss": 0.5},
            {"time": "09:05", "packet_loss": 1.0, "bandwidth": 70},
        ]
        output = capture_summary(data)
        self.assertIn("Missing bandwidth measurement | Time: 09:00", output)
        self.assertIn("Missing latency measurement | Time: 09:05", output)
        self.assertIn("Average Latency:  40.0 ms", output)
        self.assertIn("Average Packet Loss:  0.75 %", output)
        self.assertIn("Average Bandwidth:  70.0 Mbps", output)

    def test_none_metric_values(self):
        data = [
            {"time": "11:00", "latency": None, "packet_loss": None, "bandwidth": None}
        ]
        output = capture_summary(data)
        self.assertIn("Missing latency measurement | Time: 11:00", output)
        self.assertIn("Missing packet_loss measurement | Time: 11:00", output)
        self.assertIn("Missing bandwidth measurement | Time: 11:00", output)
        self.assertIn("Average Latency: No data available.", output)
        self.assertIn("Average Packet Loss: No data available.", output)
        self.assertIn("Average Bandwidth: No data available.", output)

    def test_invalid_numeric_strings(self):
        data = [
            {"time": "12:00", "latency": "unknown", "packet_loss": "N/A", "bandwidth": 50}
        ]
        output = capture_summary(data)
        self.assertIn("Invalid latency measurement ('unknown') | Time: 12:00", output)
        self.assertIn("Invalid packet_loss measurement ('N/A') | Time: 12:00", output)
        self.assertIn("Average Latency: No data available.", output)
        self.assertIn("Average Packet Loss: No data available.", output)
        self.assertIn("Average Bandwidth:  50.0 Mbps", output)

    def test_numeric_strings(self):
        data = [
            {"time": "13:00", "latency": "120", "packet_loss": "2.5", "bandwidth": "75"}
        ]
        output = capture_summary(data)
        self.assertIn("High latency detected! | Time: 13:00 | Latency: 120 ms", output)
        self.assertIn("Average Latency:  120.0 ms", output)
        self.assertIn("Average Packet Loss:  2.5 %", output)
        self.assertIn("Average Bandwidth:  75.0 Mbps", output)

    def test_non_finite_floats_rejected(self):
        data = [
            {
                "time": "14:00",
                "latency": float("nan"),
                "packet_loss": float("inf"),
                "bandwidth": float("-inf"),
            },
            {"time": "14:05", "latency": 40, "packet_loss": 1.0, "bandwidth": 80},
        ]
        output = capture_summary(data)
        self.assertIn("Invalid latency measurement (nan) | Time: 14:00", output)
        self.assertIn("Invalid packet_loss measurement (inf) | Time: 14:00", output)
        self.assertIn("Invalid bandwidth measurement (-inf) | Time: 14:00", output)
        self.assertIn("Average Latency:  40.0 ms", output)
        self.assertIn("Average Packet Loss:  1.0 %", output)
        self.assertIn("Average Bandwidth:  80.0 Mbps", output)


if __name__ == "__main__":
    unittest.main()
