# Vulnerability Scanner

## Overview

The Vulnerability Scanner is a Python-based cybersecurity tool designed to identify open ports, detect common services, analyze potential security risks, and generate a detailed vulnerability report.

This project was developed to understand fundamental cybersecurity concepts such as port scanning, service detection, vulnerability assessment, and report generation.

---

## Features

- Scan TCP ports on a target host
- Identify common network services
- Analyze service risks using a vulnerability database
- Generate detailed scan reports
- Save results to a text file
- Modular and easy-to-understand architecture

---

## Project Structure

```text
vulnerability_scanner/
│
├── main.py
│
├── scanner/
│   ├── port_scanner.py
│   ├── service_detector.py
│   └── risk_analyser.py
│
├── database/
│   └── vulnerability.json
│
├── report/
│   └── report_generator.py
│
├── output/
│   └── scan_report.txt
│
└── test_files/
    ├── test_port.py
    ├── test_service.py
    ├── test_risk.py
    └── test_report.py
```

---

## Technologies Used

- Python 3
- Socket Programming
- JSON
- File Handling

---

## How It Works

### 1. Port Scanning

The scanner checks a range of TCP ports on the target system and identifies open ports.

Example:

```text
Port 22 → Open
Port 80 → Open
```

---

### 2. Service Detection

The scanner maps open ports to commonly known services.

Example:

```text
22 → SSH
80 → HTTP
443 → HTTPS
3306 → MySQL
```

---

### 3. Risk Analysis

Detected services are compared against a vulnerability database.

Example:

```text
SSH → Medium Risk
FTP → High Risk
MySQL → High Risk
```

---

### 4. Report Generation

The final results are saved to:

```text
output/scan_report.txt
```

---

## Installation

Clone or download the project.

Ensure Python is installed:

```bash
python --version
```

---

## Running the Scanner

Execute:

```bash
python main.py
```

Enter the target IP address or domain when prompted.

Example:

```text
Enter target IP or domain: 127.0.0.1
```

---

## Sample Output

```text
==================================================
VULNERABILITY SCANNER
==================================================

Enter target IP or domain: 127.0.0.1

[*] Scanning ports...

[OPEN] Port 135
[OPEN] Port 445

[*] Detecting services and analysing risks...

Port: 135
Service: Unknown Service
Risk: Unknown

Port: 445
Service: Unknown Service
Risk: Unknown

[+] Report saved to output/scan_report.txt
```

---

## Sample Report

```text
==================================================
VULNERABILITY SCAN REPORT
==================================================

Target: 127.0.0.1

Port: 135
Service: Unknown Service
Risk: Unknown
Description: Service could not be identified.

--------------------------------------------------
```

---

## Cybersecurity Concepts Used

- TCP/IP Networking
- Port Scanning
- Socket Programming
- Service Enumeration
- Vulnerability Assessment
- Risk Classification
- Report Generation

---

## Limitations

- Uses port-based service detection
- Does not perform advanced banner grabbing
- Uses a local vulnerability database
- Scans only TCP ports
- Does not perform real CVE lookups
- Sequential scanning can be slower for large port ranges

---

## Future Enhancements

- Multithreaded scanning
- Banner grabbing for version detection
- CVE database integration
- PDF report generation
- GUI interface
- Real-time vulnerability feeds
- Severity color coding

---

## Learning Outcomes

Through this project, the following cybersecurity concepts were explored:

- Network communication using sockets
- Open port identification
- Service detection techniques
- Vulnerability assessment basics
- JSON data management
- Secure report generation

---

## Author

Dhesshwin B G 

Cybersecurity Internship Project

Python-Based Vulnerability Scanner