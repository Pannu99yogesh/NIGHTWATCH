# 🌙 NIGHTWATCH
### SOC Monitoring & Threat Detection Platform

<p align="center">
  **Turning authentication logs into actionable security insights.**
</p>

<p align="center">
  <a href="YOUR_LIVE_DEMO_URL">🚀 **LAUNCH LIVE DEMO**</a>
  &nbsp; | &nbsp;
  <a href="YOUR_GITHUB_REPOSITORY_URL">💻 **VIEW SOURCE CODE**</a>
</p>

<p align="center">
  ![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python&logoColor=white)
  ![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit&logoColor=white)
  ![Pandas](https://img.shields.io/badge/Data Analysis-Pandas-150458?logo=pandas&logoColor=white)
  ![Security](https://img.shields.io/badge/Cybersecurity-SOC%20Lab-1f6feb)
  ![Status](https://img.shields.io/badge/Status-Active-success)
</p>

---

## ✨ Overview

**NIGHTWATCH** is a Python-based Security Operations Center (SOC) monitoring and threat detection platform that analyzes authentication logs, identifies suspicious login patterns, and helps investigate potential security incidents.

It transforms raw login events into a clear security dashboard, allowing users to monitor authentication activity, detect repeated failed login attempts, and examine suspicious IP addresses.

> **Monitor activity. Detect threats. Investigate incidents.**

## 🚨 Key Features

| Feature | Description |
|---|---|
| 📊 Security Dashboard | Real-time dashboard metrics based on the loaded log dataset |
| 📁 Log Upload | Upload authentication logs through a CSV file |
| 🔍 Event Monitoring | Filter and explore login events |
| 🛡️ Brute-Force Detection | Identify IP addresses with repeated failed login attempts |
| ⚙️ Configurable Threshold | Adjust the failed-login threshold to control detection |
| 🚦 Severity Classification | Categorize detected activity by alert severity |
| 🎯 MITRE ATT&CK Mapping | Associate brute-force alerts with technique T1110 |
| 🕵️ Incident Investigation | Examine suspicious IP activity and event timelines |
| 📥 Evidence Export | Download filtered events and investigation data as CSV |

## 🖥️ Application Preview

_Add your NIGHTWATCH dashboard screenshot here after capturing it._

<!-- Save your screenshot as assets/dashboard.png and uncomment the line below. -->
<!-- ![NIGHTWATCH Dashboard](assets/dashboard.png) -->

## ⚙️ How It Works

```text
       Authentication Log CSV
                 |
                 v
          Log Ingestion
                 |
                 v
        Data Validation & Cleanup
                 |
                 v
         Detection Engine
                 |
        Failed Login Analysis
                 |
                 v
          Security Alerts
                 |
          +------+------+
          |             |
          v             v
     SOC Dashboard   Investigation
          |             |
          +------+------+
                 |
                 v
          Evidence Export
```

## 🧪 Try It Yourself

You can test NIGHTWATCH using the included synthetic authentication dataset.

1. Launch the live demo.
2. Download the sample authentication CSV from the application.
3. Upload the CSV using the sidebar.
4. Explore the security dashboard and event records.
5. Open Threat Detection to inspect generated alerts.
6. Visit Investigation to examine suspicious IP activity.

**Sample dataset:** `data/sample_auth_logs.csv`

The dataset is synthetic and intended only for demonstration and educational purposes.

## 🧰 Technology Stack

- **Language:** Python
- **Dashboard:** Streamlit
- **Data Processing:** Pandas
- **Data Format:** CSV
- **Security Framework:** MITRE ATT&CK
- **Version Control:** Git & GitHub

## 📂 Project Structure

```text
NIGHTWATCH/
│
├── app.py                  # Streamlit dashboard
├── detector.py             # Brute-force detection logic
├── requirements.txt        # Project dependencies
├── README.md               # Project documentation
│
└── data/
    ├── auth_logs.csv       # Default demonstration logs
    └── sample_auth_logs.csv # Downloadable sample dataset
```

## 🚀 Run Locally

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd NIGHTWATCH
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Launch the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 📄 Dataset Format

NIGHTWATCH expects authentication log CSV files with these columns:

| Column | Description |
|---|---|
| `timestamp` | Date and time of the event |
| `username` | Account involved in the event |
| `source_ip` | IP address associated with the event |
| `event_type` | Type of event, such as login |
| `status` | Authentication result: success or failed |

## 🎯 Detection Logic

The current detection engine identifies source IP addresses that generate failed login attempts at or above a configurable threshold.

Detected activity is assigned a severity level and presented as a security alert.

**MITRE ATT&CK reference:** [T1110 – Brute Force](https://attack.mitre.org/techniques/T1110/)

## 🔐 Project Scope & Limitations

NIGHTWATCH is an independent educational SOC monitoring project.

- Uses synthetic demonstration logs.
- Implements threshold-based brute-force detection.
- Does not replace an enterprise SIEM.
- Does not currently integrate with Elastic Stack, endpoint detection tools, or live threat-intelligence feeds.
- Detection results depend on the quality and contents of the uploaded logs.

## 👨‍💻 Author

Developed as an independent cybersecurity project to explore SOC monitoring, authentication log analysis, threat detection, and incident investigation.

---

<p align="center">
  **NIGHTWATCH — See the signals. Detect the threats.**
</p>