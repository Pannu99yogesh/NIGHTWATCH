# 🌙 NIGHTWATCH
### SOC Monitoring · Threat Detection · Incident Investigation

<p align="center">
  <strong>Turn authentication events into clear security signals.</strong><br/>
  A lightweight, interactive SOC analyst console built with Python, Pandas and Streamlit.
</p>

<p align="center">
  <a href="https://night-watch.streamlit.app/"><strong>🚀 OPEN LIVE DEMO</strong></a>
  &nbsp; · &nbsp;
  <a href="https://github.com/Pannu99yogesh/NIGHTWATCH"><strong>💻 VIEW SOURCE CODE</strong></a>
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white" />
  <img alt="Streamlit" src="https://img.shields.io/badge/Streamlit-dashboard-FF4B4B?logo=streamlit&logoColor=white" />
  <img alt="Pandas" src="https://img.shields.io/badge/Data-Pandas-150458?logo=pandas&logoColor=white" />
  <img alt="MITRE ATT%26CK" src="https://img.shields.io/badge/Framework-MITRE%20ATT%26CK-1f6feb" />
  <img alt="Status" src="https://img.shields.io/badge/Deployment-Live-success" />
</p>

---

## ⚡ At a glance

**NIGHTWATCH** is an educational Security Operations Center (SOC) monitoring project. It ingests authentication-event CSV data, summarizes login activity, applies a configurable rule to identify repeated failed logins by source IP, and provides simple investigation views for an analyst.

It is designed as a compact, hands-on demonstration of a log-analysis workflow—not as a replacement for an enterprise SIEM.

| | Capability |
|---|---|
| 📊 | **SOC overview** — total events, failed logins, suspicious IPs and detection alerts |
| 📁 | **CSV ingestion** — upload authentication logs or start with the bundled demo dataset |
| 🔎 | **Event monitoring** — filter records by source IP, status and severity |
| 🛡️ | **Brute-force rule** — flag IPs at or above a configurable failed-login threshold |
| 🚦 | **Alert severity** — classify detected IP activity as High or Critical |
| 🕵️ | **Incident investigation** — inspect an IP's event history, summary and timeline |
| 📥 | **Evidence export** — download filtered events and investigation records as CSV |
| 🎯 | **MITRE ATT&CK context** — map the brute-force detection to [T1110 – Brute Force](https://attack.mitre.org/techniques/T1110/) |

## 🚀 Try the live application

**[Launch NIGHTWATCH](https://night-watch.streamlit.app/)**

1. Open the live app.
2. Use the sidebar's **Download Sample CSV** button to get the example authentication dataset.
3. Upload the CSV through the sidebar uploader.
4. Explore **Overview**, **Security Events**, **Threat Detection** and **Investigation**.
5. Adjust the brute-force threshold and observe how the alerts change.
6. Export filtered events or investigation evidence as CSV.

> The included example records use synthetic data and documentation-only IP ranges. Do not upload confidential, personal, or production security logs to this public demonstration.

## 🖼️ Dashboard screenshots

Explore the main NIGHTWATCH analyst views below.

| SOC Overview | Security Event Monitor |
|---|---|
| ![NIGHTWATCH SOC Overview](assets/overview.png) | ![NIGHTWATCH Security Event Monitor](assets/security-events.png) |

| Threat Detection Engine | Incident Investigation |
|---|---|
| ![NIGHTWATCH Threat Detection](assets/threat-detection.png) | ![NIGHTWATCH Incident Investigation](assets/investigation.png) |

## 🖥️ Application walkthrough

The application is organized around four analyst views:

### 1. Security Operations Overview
A high-level snapshot of loaded events, failed logins, suspicious source IPs and detection alerts, with login-activity and alert-severity charts.

### 2. Security Event Monitor
A searchable working view of authentication records, with filters for source IP, authentication status and severity. Filtered records can be exported.

### 3. Threat Detection Engine
Displays IP addresses that meet the configured failed-login threshold, along with attempt counts and severity. The current rule is associated with MITRE ATT&CK T1110.

### 4. Incident Investigation
Select an IP address to review its event totals, failed and successful logins, assessment, event timeline and downloadable evidence.

## 🔬 Detection logic

The current rule:

1. Selects events where `event_type` is `login` and `status` is `failed`.
2. Groups those failed events by `source_ip`.
3. Flags an IP when its failed-attempt count is greater than or equal to the selected threshold.
4. Assigns **Critical** severity at 10 or more failed attempts; otherwise assigns **High**.

The default threshold in the interface is **5**.

**Important:** This is a basic count-based demonstration rule. It currently counts across the entire uploaded dataset; it does not implement a rolling time window, account-distribution analysis, allowlists, enrichment, or alert correlation. A flagged IP is a lead for review, not proof of malicious activity.

## 📄 Input data format

The current uploader accepts **CSV authentication logs** with these required column names:

| Column | Meaning | Example |
|---|---|---|
| `timestamp` | Date and time of the event | `2026-11-30 09:00:00` |
| `username` | Account involved | `admin` |
| `source_ip` | Source IP address | `203.0.113.45` |
| `event_type` | Event category | `login` |
| `status` | Authentication result | `failed` or `success` |

Column names are normalized for case and surrounding whitespace. The current version expects the required field names; arbitrary schemas and non-authentication files are not automatically mapped.

## 🧰 Technology

- **Python** — application logic
- **Streamlit** — interactive web interface
- **Pandas** — CSV ingestion, normalization and analysis
- **Git & GitHub** — version control and source hosting
- **Streamlit Community Cloud** — public demo deployment
- **MITRE ATT&CK** — detection-technique reference

## 📁 Repository structure

```text
NIGHTWATCH/
├── app.py                    # Streamlit application and dashboard views
├── detector.py               # Threshold-based brute-force detection
├── requirements.txt          # Python dependencies
├── README.md                 # Project documentation
└── data/
    ├── auth_logs.csv         # Default demonstration dataset
    └── sample_auth_logs.csv  # Downloadable sample dataset
```

## 💻 Run locally

### 1. Clone the repository

```bash
git clone https://github.com/Pannu99yogesh/NIGHTWATCH.git
cd NIGHTWATCH
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

**Windows PowerShell**

```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start NIGHTWATCH

```bash
streamlit run app.py
```

Streamlit will print a local URL (usually `http://localhost:8501`) to open in your browser.

## 🗺️ Useful references

- **Live application:** https://night-watch.streamlit.app/
- **GitHub repository:** https://github.com/Pannu99yogesh/NIGHTWATCH
- **MITRE ATT&CK – T1110 Brute Force:** https://attack.mitre.org/techniques/T1110/
- **Streamlit documentation:** https://docs.streamlit.io/
- **Pandas documentation:** https://pandas.pydata.org/docs/

## 🔐 Scope and limitations

NIGHTWATCH is an independent educational SOC monitoring lab.

- It analyzes authentication-event data supplied by the user or included as synthetic demo data.
- Detection is based on a configurable failed-login count per source IP across the loaded dataset.
- It is not an enterprise SIEM, EDR, SOAR or incident-response platform.
- It does not currently connect to Elastic / ELK, Windows Event Forwarding, endpoint agents, firewalls, cloud logs or live threat-intelligence feeds.
- It does not perform malware analysis, automated containment or real-time network monitoring.
- Detection quality depends on the completeness, correctness and format of the input data.

## 👤 Author

Built as a hands-on cybersecurity portfolio project to explore authentication-log analysis, SOC dashboards, rule-based detection and incident investigation.

---

<p align="center">
  <strong>🌙 NIGHTWATCH — See the signals. Investigate with context.</strong><br/>
  <a href="https://night-watch.streamlit.app/">Live Demo</a> ·
  <a href="https://github.com/Pannu99yogesh/NIGHTWATCH">Source Code</a>
</p>
