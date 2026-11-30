
import streamlit as st
import pandas as pd
import io

from detector import detect_brute_force


# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="NIGHTWATCH | SOC Console",
    page_icon="🌙",
    layout="wide"
)


REQUIRED_COLUMNS = [
    "timestamp",
    "username",
    "source_ip",
    "event_type",
    "status"
]


# ---------------- SAMPLE DATASET ----------------

SAMPLE_CSV = """timestamp,username,source_ip,event_type,status
2026-11-28 09:00:00,admin,203.0.113.45,login,failed
2026-11-28 09:00:10,admin,203.0.113.45,login,failed
2026-11-28 09:00:20,admin,203.0.113.45,login,failed
2026-11-28 09:00:30,admin,203.0.113.45,login,failed
2026-11-28 09:00:40,admin,203.0.113.45,login,failed
2026-11-28 09:02:00,yogesh,192.168.1.10,login,success
2026-11-28 09:03:00,rahul,198.51.100.22,login,failed
2026-11-28 09:03:10,rahul,198.51.100.22,login,failed
2026-11-28 09:05:00,admin,192.168.1.15,login,success
2026-11-28 09:06:00,priya,198.51.100.22,login,failed
"""


# ---------------- DATA LOADING ----------------

def load_logs():

    uploaded = st.sidebar.file_uploader(
        "Upload Authentication Logs (CSV)",
        type=["csv"]
    )

    st.sidebar.download_button(
        label="⬇️ Download Sample CSV",
        data=SAMPLE_CSV,
        file_name="nightwatch_sample_logs.csv",
        mime="text/csv",
        use_container_width=True
    )

    try:

        # Select uploaded file or default dataset
        if uploaded is not None:
            file_bytes = uploaded.getvalue()
            source = "Uploaded CSV"

        else:
            with open("data/auth_logs.csv", "rb") as file:
                file_bytes = file.read()

            source = "Demo Dataset"

        # Read CSV using common separators
        logs = None

        separators = [None, ",", ";", "\t", "|"]

        for separator in separators:

            try:

                candidate = pd.read_csv(
                    io.BytesIO(file_bytes),
                    sep=separator,
                    engine="python",
                    encoding="utf-8-sig"
                )

                # Normalize column names
                candidate.columns = (
                    candidate.columns
                    .astype(str)
                    .str.strip()
                    .str.lower()
                )

                logs = candidate

                if set(REQUIRED_COLUMNS).issubset(
                    set(candidate.columns)
                ):
                    break

            except Exception:
                continue

        if logs is None:
            st.error("Unable to read the CSV file.")
            st.stop()

        # Validate required columns
        missing = [
            col for col in REQUIRED_COLUMNS
            if col not in logs.columns
        ]

        if missing:

            st.error(
                "Missing required columns: "
                + ", ".join(missing)
            )

            st.write("Columns detected in your file:")
            st.write(logs.columns.tolist())

            st.info(
                "Required columns: "
                + ", ".join(REQUIRED_COLUMNS)
            )

            st.stop()

        # Normalize data
        logs["timestamp"] = pd.to_datetime(
            logs["timestamp"],
            errors="coerce"
        )

        logs["username"] = (
            logs["username"].astype(str).str.strip()
        )

        logs["source_ip"] = (
            logs["source_ip"].astype(str).str.strip()
        )

        logs["event_type"] = (
            logs["event_type"].astype(str).str.strip().str.lower()
        )

        logs["status"] = (
            logs["status"].astype(str).str.strip().str.lower()
        )

        # Remove invalid records
        logs = logs.dropna(
            subset=["timestamp", "source_ip"]
        )

        if logs.empty:
            st.error("No valid security events found in the CSV.")
            st.stop()

        return logs, source

    except Exception as error:

        st.error(
            f"Unable to load security logs: {error}"
        )

        st.stop()


# ---------------- APPLICATION HEADER ----------------

st.title("🌙 NIGHTWATCH")

st.caption(
    "SOC Monitoring | Threat Detection | Incident Investigation"
)

st.sidebar.title("🌙 NIGHTWATCH")
st.sidebar.caption("SOC Analyst Console")


# ---------------- NAVIGATION ----------------

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Overview",
        "Security Events",
        "Threat Detection",
        "Investigation"
    ]
)


# ---------------- LOAD DATA ----------------

logs, data_source = load_logs()


# ---------------- DETECTION SETTINGS ----------------

threshold = st.sidebar.slider(
    "Brute-force detection threshold",
    min_value=3,
    max_value=15,
    value=5
)


# ---------------- THREAT DETECTION ----------------

alerts = detect_brute_force(
    logs,
    threshold
)

alert_ips = set(
    alerts["source_ip"].astype(str)
)

logs = logs.copy()

logs["severity"] = logs["source_ip"].apply(
    lambda ip: (
        "High" if ip in alert_ips else "Low"
    )
)


# ---------------- METRICS ----------------

failed_count = (
    logs["status"] == "failed"
).sum()

success_count = (
    logs["status"] == "success"
).sum()

suspicious_count = len(alert_ips)


# ---------------- SIDEBAR INFORMATION ----------------

st.sidebar.divider()

st.sidebar.caption(
    f"Data source: {data_source}"
)

st.sidebar.caption(
    f"Events loaded: {len(logs)}"
)


# =====================================================
#                    OVERVIEW
# =====================================================

if page == "Overview":

    st.subheader(
        "Security Operations Overview"
    )

    st.write(
        "Live analysis of the currently loaded authentication logs."
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Events",
        len(logs)
    )

    col2.metric(
        "Failed Logins",
        int(failed_count)
    )

    col3.metric(
        "Suspicious IPs",
        suspicious_count
    )

    col4.metric(
        "Detection Alerts",
        len(alerts)
    )

    st.divider()

    left, right = st.columns(2)

    with left:

        st.subheader("Login Activity")

        activity = pd.DataFrame({
            "Event Type": [
                "Failed",
                "Successful"
            ],
            "Count": [
                int(failed_count),
                int(success_count)
            ]
        })

        st.bar_chart(
            activity.set_index("Event Type")
        )

    with right:

        st.subheader("Alert Severity")

        if not alerts.empty:

            severity_data = pd.DataFrame({
                "Severity": ["High"],
                "Count": [len(alerts)]
            })

            st.bar_chart(
                severity_data.set_index("Severity")
            )

        else:

            st.success(
                "No brute-force alerts detected."
            )

    st.divider()

    st.subheader(
        "Recent Security Activity"
    )

    st.dataframe(
        logs.sort_values(
            "timestamp",
            ascending=False
        ).head(10),
        use_container_width=True,
        hide_index=True
    )


# =====================================================
#                  SECURITY EVENTS
# =====================================================

elif page == "Security Events":

    st.subheader(
        "📋 Security Event Monitor"
    )

    st.write(
        "Search, filter and examine authentication events."
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        ip_options = (
            ["All"]
            + sorted(logs["source_ip"].unique().tolist())
        )

        selected_ip = st.selectbox(
            "Filter by IP",
            ip_options
        )

    with col2:

        status_options = (
            ["All"]
            + sorted(logs["status"].unique().tolist())
        )

        selected_status = st.selectbox(
            "Filter by Status",
            status_options
        )

    with col3:

        severity_options = [
            "All",
            "High",
            "Low"
        ]

        selected_severity = st.selectbox(
            "Filter by Severity",
            severity_options
        )

    filtered = logs.copy()

    if selected_ip != "All":

        filtered = filtered[
            filtered["source_ip"] == selected_ip
        ]

    if selected_status != "All":

        filtered = filtered[
            filtered["status"] == selected_status
        ]

    if selected_severity != "All":

        filtered = filtered[
            filtered["severity"] == selected_severity
        ]

    st.metric(
        "Matching Events",
        len(filtered)
    )

    st.dataframe(
        filtered.sort_values(
            "timestamp",
            ascending=False
        ),
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "⬇️ Download Filtered Events",
        data=filtered.to_csv(index=False),
        file_name="nightwatch_security_events.csv",
        mime="text/csv"
    )


# =====================================================
#                  THREAT DETECTION
# =====================================================

elif page == "Threat Detection":

    st.subheader(
        "🚨 Threat Detection Engine"
    )

    st.write(
        "Identify repeated failed login attempts "
        "that may indicate brute-force activity."
    )

    st.metric(
        "Detected Suspicious IPs",
        len(alerts)
    )

    if not alerts.empty:

        st.error(
            "Potential brute-force activity detected!"
        )

        st.dataframe(
            alerts,
            use_container_width=True,
            hide_index=True
        )

        st.subheader(
            "Detection Details"
        )

        for _, alert in alerts.iterrows():

            st.warning(
                f"Source IP: {alert['source_ip']} | "
                f"Failed attempts: {alert['failed_attempts']} | "
                f"Severity: {alert['severity']}"
            )

            st.caption(
                "MITRE ATT&CK: T1110 — Brute Force"
            )

    else:

        st.success(
            "No brute-force activity detected."
        )

    st.info(
        f"Detection rule: Flag source IPs with "
        f"{threshold} or more failed login attempts."
    )


# =====================================================
#               INCIDENT INVESTIGATION
# =====================================================

elif page == "Investigation":

    st.subheader(
        "🔎 Incident Investigation"
    )

    available_ips = sorted(
        logs["source_ip"].unique().tolist()
    )

    if not available_ips:

        st.warning(
            "No IP addresses available for investigation."
        )

    else:

        selected_ip = st.selectbox(
            "Select IP address to investigate",
            available_ips
        )

        investigation = logs[
            logs["source_ip"] == selected_ip
        ].copy()

        investigation = investigation.sort_values(
            "timestamp"
        )

        total = len(investigation)

        failed = int(
            (investigation["status"] == "failed").sum()
        )

        successful = int(
            (investigation["status"] == "success").sum()
        )

        st.divider()

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Events",
            total
        )

        col2.metric(
            "Failed Logins",
            failed
        )

        col3.metric(
            "Successful Logins",
            successful
        )

        st.divider()

        st.subheader(
            "Incident Assessment"
        )

        if selected_ip in alert_ips:

            st.error(
                "HIGH PRIORITY — Suspicious Login Activity"
            )

            st.write(
                f"Source IP **{selected_ip}** generated "
                f"**{failed} failed login attempts**. "
                "This matches the configured brute-force detection rule."
            )

            st.markdown(
                "**MITRE ATT&CK Mapping**"
            )

            st.write(
                "T1110 — Brute Force"
            )

            st.markdown(
                "**Recommended Analyst Actions**"
            )

            st.write(
                "1. Review authentication activity associated with this IP.\n"
                "2. Check whether any successful login followed the failures.\n"
                "3. Review related account activity and other security logs.\n"
                "4. Escalate according to the organization's incident response policy."
            )

        else:

            st.success(
                "No brute-force threshold exceeded for this IP."
            )

            st.write(
                f"The selected IP generated {failed} failed and "
                f"{successful} successful login events."
            )

        st.divider()

        st.subheader(
            "Event Timeline"
        )

        if not investigation.empty:

            timeline = (
                investigation
                .set_index("timestamp")
                .resample("1min")
                .size()
            )

            st.line_chart(timeline)

        st.subheader(
            "Investigation Evidence"
        )

        st.dataframe(
            investigation,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "⬇️ Download Investigation Evidence",
            data=investigation.to_csv(index=False),
            file_name="nightwatch_investigation.csv",
            mime="text/csv"
        )


# =====================================================
#                       FOOTER
# =====================================================

st.divider()

st.caption(
    "NIGHTWATCH | Educational SOC Monitoring Lab | "
    "Detection results are based on the supplied log data."
)
