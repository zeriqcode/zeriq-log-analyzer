# ZERIQ Log Analyzer

![Version](https://img.shields.io/badge/version-2.0-blue)
![Python](https://img.shields.io/badge/Python-3.x-yellow)
![Platform](https://img.shields.io/badge/platform-macOS%20%7C%20Windows%20%7C%20Linux-lightgrey)
![Purpose](https://img.shields.io/badge/purpose-Defensive%20Security-green)

A Python-based security log analysis tool designed to identify suspicious activity, monitor login events, classify security alerts, and generate reports.

## Overview

ZERIQ Log Analyzer is an educational cybersecurity project inspired by Security Operations Center (SOC) workflows.

It processes sample security logs locally and produces basic security statistics and alerts.

## Features

| Feature | Description |
|---|---|
| Log Analysis | Reads and processes security logs |
| Failed Login Detection | Identifies failed login events |
| IP Activity Tracking | Counts events associated with IP addresses |
| Severity Classification | Assigns LOW, MEDIUM and HIGH labels |
| Event Statistics | Summarizes login and error activity |
| Report Generation | Exports analysis into a TXT report |
| Raw Log Viewer | Displays original log entries |

## Technologies

- Python 3
- pathlib
- collections
- datetime

No external Python packages are required.

## Project Structure

```text
zeriq-log-analyzer/
├── main.py
├── sample_logs.txt
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/zeriq-log-analyzer.git
```

Enter the project directory:

```bash
cd zeriq-log-analyzer
```

Run the application:

```bash
python3 main.py
```

## Menu

```text
[1] Analyze Security Logs
[2] View Raw Logs
[3] Export Security Report
[0] Exit
```

## Security Analysis

The analyzer provides:
- Login activity statistics
- Failed login event identification
- IP event frequency
- Basic severity classification
- Exportable security reports

Severity thresholds are illustrative and should not be interpreted as proof of malicious activity.

## Privacy

- Processes files locally.
- Makes no external network requests.
- Requires no API keys.
- Uses sample log data for demonstrations.

Do not upload private logs, credentials, personal information, or sensitive security reports.

## Limitations

This project is an educational log analyzer, not a production SIEM or intrusion detection system.

Its detection rules are basic heuristics and may produce false positives or miss suspicious activity.

## Future Development

- [ ] Graphical SOC dashboard
- [ ] Improved log parsing
- [ ] More advanced event classification
- [ ] JSON report export
- [ ] Automated unit tests
- [ ] Additional log formats

## Developer

**ZERIQ**

Cybersecurity | Python Development | Defensive Security

**Version:** 2.0

---

Built by ZERIQ.