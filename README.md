
# Python SOC Automation and Network Threat Detection Home Lab

## Project Overview

This project demonstrates a Python-based Security Operations Center (SOC) automation workflow for detecting anomalous ICMP network traffic in an isolated virtual environment.

The lab uses Kali Linux to generate controlled network traffic and Ubuntu to capture, investigate, and analyze network packets. Wireshark and TShark are used for packet analysis and data extraction, while a Python-based detection script identifies unusual network activity and generates threshold-based security alerts.

The project focuses on practical SOC operations, network traffic analysis, security automation, and anomaly detection.

## Objectives

- Build an isolated cybersecurity home lab using Oracle VirtualBox.
- Configure static IP addresses and validate network connectivity.
- Capture and investigate network traffic using Wireshark.
- Extract network packet information into CSV files using TShark.
- Develop a Python-based network traffic detection script.
- Differentiate normal ICMP traffic from anomalous traffic.
- Generate and document security alerts.
- Develop practical SOC monitoring and investigation skills.

## Tools and Technologies

| Tool | Purpose |
|---|---|
| Oracle VirtualBox | Virtual lab environment |
| Kali Linux | Controlled network traffic generation |
| Ubuntu Linux | SOC monitoring and analysis |
| Wireshark | Network packet capture and investigation |
| TShark | Command-line packet analysis and CSV extraction |
| Python | Automated traffic analysis and anomaly detection |
| ICMP | Network protocol used for detection testing |
| CSV | Structured network packet data |
| GitHub | Version control and project documentation |

## Lab Architecture

```mermaid
flowchart TD
    A["Kali Linux - 192.168.50.10"] --> B["Isolated VirtualBox Internal Network"]
    B --> C["Ubuntu - 192.168.50.20"]
    C --> D["Wireshark Packet Capture"]
    D --> E["TShark CSV Extraction"]
    E --> F["Python Detection Script"]
    F --> G{"Detection Threshold Reached?"}
    G -->|No| H["NORMAL - Traffic Below Threshold"]
    G -->|Yes| I["ALERT - Unusual ICMP Traffic"]
    H --> J["Normal Analysis Report"]
    I --> K["Security Alert Report"]
```

### Network Configuration

| Machine | IP Address | Network Interface | Role |
|---|---|---|---|
| Kali Linux | 192.168.50.10/24 | eth0 | Test traffic generation |
| Ubuntu | 192.168.50.20/24 | enp0s3 | SOC monitoring server |

Both virtual machines communicate through an isolated VirtualBox internal network, providing a controlled environment for network security testing.

## Project Implementation

### 1. Network Configuration and Connectivity Testing

Configured static IPv4 addresses for Kali Linux and Ubuntu.

Verified network connectivity using ICMP echo requests and confirmed successful communication between the two virtual machines with 0% packet loss.

### 2. Normal Network Traffic Capture

Generated normal ICMP traffic from Kali Linux and captured the network packets on Ubuntu using Wireshark.

The normal traffic capture contained 10 ICMP echo requests and 10 corresponding echo replies.

The captured network traffic was saved as `normal_traffic.pcapng`.

### 3. Network Packet Data Extraction

Used TShark to extract relevant packet information from the captured network traffic and export it into CSV format.

The extracted fields included:

- Relative packet timestamp
- Source IP address
- Destination IP address
- ICMP message type
- Ethernet frame length

The structured CSV datasets were used as input for the Python detection script.

### 4. Python SOC Automation

Developed a Python script named `soc_detection.py` to analyze captured network traffic and identify unusual ICMP request activity.

The script uses the following Python standard library modules:

- `csv` — Reads structured network packet data.
- `sys` — Accepts the input filename through command-line arguments.
- `defaultdict` — Tracks network activity by source IP address.
- `deque` — Maintains packet timestamps within a sliding time window.

#### Detection Configuration

| Parameter | Value |
|---|---|
| Protocol | ICMP |
| ICMP message type | 8 — Echo Request |
| Detection threshold | 15 echo requests |
| Detection window | 10 seconds |
| Analysis method | Sliding-window threshold detection |
| Tracking method | Source IP address |
| Alert condition | Request count greater than or equal to 15 |

The script processes ICMP echo requests, groups them by source IP address, and calculates the maximum number of requests observed within a sliding 10-second window.

If the request count reaches or exceeds the configured threshold, the script generates a security alert. Otherwise, the traffic is classified as normal under the configured detection rule.

### 5. Controlled High-Volume Traffic Simulation

Generated higher-volume ICMP traffic within the isolated virtual laboratory to validate the detection mechanism.

The captured traffic contained 25 ICMP echo requests and 25 corresponding echo replies.

The traffic was exported into `high_volume_traffic.csv` and analyzed using the Python detection script.

### 6. Security Alert Investigation

Investigated the detected network activity using Wireshark.

Applied the following Wireshark display filter to identify ICMP echo requests originating from the test machine:

```text
icmp.type == 8 && ip.src == 192.168.50.10
```

This allowed the identification and verification of the source IP address, destination IP address, ICMP message type, and request frequency.

### 7. Security Report Generation

Saved the Python analysis results into text files using command-line output redirection through `tee`.

The reports document the analyzed dataset, detection threshold, source IP address, peak request count, and detection outcome.

## Detection Results

| Test Scenario | Peak ICMP Requests | Detection Threshold | Result |
|---|---:|---:|---|
| Normal Traffic | 10 | 15 | NORMAL |
| High-Volume Traffic | 25 | 15 | ALERT |

The Python detection script successfully distinguished the normal traffic sample from the higher-volume traffic sample using a predefined detection threshold.

### Normal Traffic Analysis

```text
=== SOC NETWORK TRAFFIC ANALYSIS ===
File: normal_traffic.csv
Threshold: 15 requests in 10 seconds

Source IP: 192.168.50.10
Peak ICMP requests: 10
[NORMAL] Traffic below threshold.
```

### High-Volume Traffic Analysis

```text
=== SOC NETWORK TRAFFIC ANALYSIS ===
File: high_volume_traffic.csv
Threshold: 15 requests in 10 seconds

Source IP: 192.168.50.10
Peak ICMP requests: 25
[ALERT] Unusual ICMP traffic detected!
```

## Security Findings

| Finding | Details |
|---|---|
| Source IP | 192.168.50.10 |
| Destination IP | 192.168.50.20 |
| Protocol | ICMP |
| Detection method | Threshold-based anomaly detection |
| Detection window | 10 seconds |
| Detection threshold | 15 echo requests |
| Peak observed requests | 25 |
| Detection outcome | Security alert generated |

The higher-volume traffic exceeded the configured detection threshold and triggered a security alert.

This demonstrates how automated network traffic analysis can assist SOC analysts in identifying potentially suspicious activity for further investigation.

The alert represents an anomaly detected under controlled laboratory conditions and does not independently confirm a denial-of-service attack.

## Repository Structure

```text
Python-SOC-Automation-Home-Lab/
│
├── data/
│   ├── normal_traffic.csv
│   └── high_volume_traffic.csv
│
├── reports/
│   ├── normal_analysis.txt
│   └── alert_analysis.txt
│
├── screenshots/
│   ├── 01-network-configuration.png
│   ├── 02-connectivity-test.png
│   ├── 03-normal-traffic-capture.png
│   ├── 05-normal-traffic-detection.png
│   ├── 06-high-volume-traffic.png
│   ├── 07-wireshark-investigation.png
│   └── 08-final-detection-results.png
│
├── soc_detection.py
├── .gitignore
└── README.md
```

## Usage

### Prerequisites

- Python 3
- Git

No external Python packages are required because the detection script uses Python standard library modules.

### Clone the Repository

```bash
git clone https://github.com/tannveerakash/Python-SOC-Automation-Home-Lab.git

cd Python-SOC-Automation-Home-Lab
```

### Analyze Normal Network Traffic

```bash
python3 soc_detection.py data/normal_traffic.csv
```

### Analyze High-Volume Network Traffic

```bash
python3 soc_detection.py data/high_volume_traffic.csv
```

### Generate Analysis Reports

```bash
python3 soc_detection.py data/normal_traffic.csv | tee reports/normal_analysis.txt
```

```bash
python3 soc_detection.py data/high_volume_traffic.csv | tee reports/alert_analysis.txt
```

### Project Files

**Python Source Code**

- [Python SOC Detection Script](soc_detection.py)

**Network Traffic Datasets**

- [Normal Traffic Dataset](data/normal_traffic.csv)
- [High-Volume Traffic Dataset](data/high_volume_traffic.csv)

**Security Analysis Reports**

- [Normal Traffic Analysis Report](reports/normal_analysis.txt)
- [Security Alert Analysis Report](reports/alert_analysis.txt)

## Project Screenshots

### 1. Network Configuration

Configured a static IPv4 address on Ubuntu and verified connectivity with Kali Linux.

![Network Configuration](screenshots/01-network-configuration.png)

### 2. Network Connectivity Testing

Validated communication between Kali Linux and Ubuntu with 0% packet loss.

![Network Connectivity Testing](screenshots/02-connectivity-test.png)

### 3. Normal ICMP Traffic Capture

Captured normal ICMP echo requests and replies using Wireshark on the Ubuntu monitoring server.

![Normal ICMP Traffic Capture](screenshots/03-normal-traffic-capture.png)

### 4. Normal Traffic Detection

The Python script identified a peak of 10 ICMP requests, which remained below the configured detection threshold of 15 requests within 10 seconds.

![Normal Traffic Detection](screenshots/05-normal-traffic-detection.png)

### 5. Controlled High-Volume Traffic Simulation

Generated higher-volume ICMP traffic within the isolated virtual laboratory to validate the detection mechanism.

![High Volume Traffic Simulation](screenshots/06-high-volume-traffic.png)

### 6. Wireshark Network Traffic Investigation

Investigated captured network traffic using Wireshark display filters and verified ICMP echo requests originating from the test machine.

![Wireshark Network Traffic Investigation](screenshots/07-wireshark-investigation.png)

### 7. Final Python Detection Results

Successfully validated the automated detection mechanism by comparing normal and higher-volume network traffic.

- Normal traffic: 10 requests — NORMAL
- High-volume traffic: 25 requests — ALERT
- Detection threshold: 15 requests in 10 seconds

![Final Python Detection Results](screenshots/08-final-detection-results.png)

## Skills Demonstrated

- Security Operations Center (SOC) fundamentals
- Network security monitoring
- Python security automation
- Threshold-based anomaly detection
- Sliding-window traffic analysis
- Network packet capture and investigation
- Wireshark display filtering
- TShark command-line analysis
- CSV data processing
- Security alert investigation
- Linux networking and administration
- Incident documentation and reporting
- VirtualBox lab configuration
- GitHub project documentation

## Limitations

- The current detection mechanism focuses on IPv4 ICMP echo requests.
- Network traffic is analyzed from previously captured CSV datasets rather than through continuous real-time monitoring.
- The configured threshold is designed for laboratory validation and would require tuning for production environments.
- The script assumes that input packet timestamps are in chronological order.
- Legitimate high-volume ICMP activity may trigger alerts and require further investigation.
- The current implementation generates terminal-based alerts and text reports rather than integrating with an enterprise SIEM.

## Future Improvements

- Implement real-time network traffic monitoring.
- Add detection rules for additional network protocols.
- Generate structured JSON security alerts.
- Integrate automated alerts with SIEM platforms such as Wazuh.
- Develop configurable detection thresholds.
- Implement input validation, exception handling, and automated tests.
- Build a centralized security monitoring dashboard.
- Reduce false positives through baseline traffic analysis.

## Conclusion

This project demonstrates the implementation of a Python-based SOC automation workflow for detecting anomalous network traffic in an isolated cybersecurity home lab.

By combining Wireshark, TShark, and Python, the project successfully captured network traffic, extracted structured packet data, analyzed ICMP activity, and generated security alerts based on a predefined detection threshold.

The project strengthened practical skills in network security monitoring, Python automation, anomaly detection, security investigation, and technical documentation relevant to SOC Analyst and Cybersecurity Analyst roles.

## Disclaimer

All network traffic was generated, captured, and analyzed within an authorized and isolated virtual laboratory for educational, research, and defensive cybersecurity purposes.

## Author

**Tanveer Akash Matha**

M.S. Cybersecurity | Wright State University

- [LinkedIn](https://www.linkedin.com/in/tanveer-akash-matha-4ab335204/)
- [GitHub](https://github.com/tannveerakash)
