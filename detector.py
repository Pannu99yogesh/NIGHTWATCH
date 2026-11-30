
import pandas as pd


def detect_brute_force(logs, threshold=5):

    # Consider only failed login attempts
    failed_logs = logs[
        (logs["event_type"] == "login") &
        (logs["status"] == "failed")
    ]

    # Count failed attempts from each IP
    ip_counts = (
        failed_logs.groupby("source_ip")
        .size()
        .reset_index(name="failed_attempts")
    )

    # Identify IPs exceeding the threshold
    alerts = ip_counts[
        ip_counts["failed_attempts"] >= threshold
    ].copy()

    # Assign severity
    alerts["severity"] = alerts["failed_attempts"].apply(
        lambda count: "Critical" if count >= 10 else "High"
    )

    return alerts.sort_values(
        by="failed_attempts",
        ascending=False
    )
