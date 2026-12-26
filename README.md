
# Python SOC Automation and Network Threat Detection Home Lab

## Project Overview

This project demonstrates a Python-based Security Operations Center (SOC) automation workflow for detecting anomalous ICMP network traffic in an isolated virtual environment.

The lab uses Kali Linux to generate controlled network traffic and Ubuntu to capture, analyze, and process network packets. Python automation identifies unusual ICMP activity using threshold-based detection and generates security alerts.

## Objectives

- Build an isolated cybersecurity home lab.
- Capture and analyze network traffic using Wireshark.
- Extract packet information into CSV files using TShark.
- Develop a Python-based network traffic detection script.
- Differentiate normal traffic from anomalous traffic.
- Generate and document security alerts.
- Understand SOC monitoring and investigation workflows.

## Tools and Technologies

| Tool | Purpose |
|---|---|
| Oracle VirtualBox | Virtual lab environment |
| Kali Linux | Controlled network traffic generation |
| Ubuntu Linux | SOC monitoring and analysis |
| Wireshark | Network packet capture and investigation |
| TShark | Command-line packet extraction |
| Python | Automated traffic analysis and detection |
| ICMP | Network traffic used for detection |
| CSV | Structured packet data |
| GitHub | Project documentation |

## Lab Architecture

```mermaid
flowchart TD
    A["Kali Linux - 192.168.50.10"] --> B["Isolated VirtualBox Network"]
    B --> C["Ubuntu - 192.168.50.20"]
    C --> D["Wireshark Packet Capture"]
    D --> E["TShark CSV Extraction"]
    E --> F["Python Detection Script"]
    F --> G["Normal Traffic Report"]
    F --> H["Security Alert Report"]
```

## Network Configuration

| Machine | IP Address | Interface | Role |
|---|---|---|---|
| Kali Linux | 192.168.50.10/24 | eth0 | Test traffic generation |
| Ubuntu | 192.168.50.20/24 | enp0s3 | SOC monitoring server |

Both virtual machines communicate through an isolated VirtualBox internal network.

## Project Implementation

### 1. Network Configuration and Connectivity Testing

Configured static IP addresses and verified communication between Kali Linux and Ubuntu using ICMP echo requests.

### 2. Normal Network Traffic Capture

Generated normal ICMP traffic from Kali Linux and captured the packets on Ubuntu using Wireshark.

The captured traffic was saved as `normal_traffic.pcapng`.

### 3. Packet Data Extraction

Used TShark to extract relevant packet information into CSV format, including:

- Packet timestamp
- Source IP address
- Destination IP address
- ICMP message type
- Frame length

### 4. Python Detection Automation

Developed a Python script to analyze ICMP echo requests and identify unusual traffic based on a configured threshold.

Detection configuration:

- Threshold: 15 ICMP echo requests
- Time window: 10 seconds

The script analyzes request activity by source IP address and generates an alert when the configured detection threshold is reached or exceeded, subject to the script's implementation.

### 5. High-Volume Traffic Simulation

Generated controlled, higher-volume ICMP traffic within the isolated lab to validate the detection mechanism.

The traffic was captured using Wireshark and analyzed using the Python script.

### 6. Security Alert Investigation

Investigated the detected traffic using Wireshark display filters to identify the source IP address, destination IP address, and ICMP echo requests.

## Detection Results

| Test Scenario | Peak ICMP Requests | Threshold | Result |
|---|---:|---:|---|
| Normal Traffic | 10 | 15 | NORMAL |
| High-Volume Traffic | 25 | 15 | ALERT |

The Python detection script successfully distinguished the normal traffic sample from the higher-volume traffic sample.

## Security Findings

- Source IP: 192.168.50.10
- Destination IP: 192.168.50.20
- Protocol: ICMP
- Detection type: Threshold-based network anomaly detection
- Peak observed requests: 25 within the configured detection window
- Alert: Unusual ICMP traffic detected

The alert demonstrates a successful detection of anomalous traffic under controlled laboratory conditions. It does not independently establish that a denial-of-service attack occurred.

## Usage

From the directory containing the Python script and CSV files, run:

```bash
python3 soc_detection.py normal_traffic.csv
```

To analyze the higher-volume traffic sample:

```bash
python3 soc_detection.py high_volume_traffic.csv
```

## Project Screenshots

Screenshots will document the following stages:

- Network configuration and connectivity testing
- Normal ICMP traffic capture
- CSV packet data extraction
- High-volume traffic simulation
- Wireshark traffic investigation
- Python detection results

## Skills Demonstrated

- Security Operations Center fundamentals
- Network security monitoring
- Python security automation
- Network traffic analysis
- Wireshark and TShark
- Threshold-based anomaly detection
- Security alert investigation
- Linux networking
- Incident documentation
- Virtual lab configuration

## Limitations and Future Improvements

- The current detection mechanism focuses on ICMP echo requests.
- Packet analysis is performed on previously captured traffic rather than continuously monitoring a live network.
- Future improvements may include real-time monitoring, JSON alert generation, additional network protocols, and SIEM integration.

## Conclusion

This project demonstrates how Python automation and network packet analysis can support SOC monitoring and security investigations by identifying unusual network activity and generating threshold-based alerts.

## Disclaimer

All network traffic was generated and analyzed in an authorized, isolated virtual laboratory for educational and defensive cybersecurity purposes.

## Author

Tanveer Akash Matha

M.S. Cybersecurity | Wright State University

[LinkedIn](https://www.linkedin.com/in/tanveer-akash-matha-4ab335204/)

[GitHub](https://github.com/tannveerakash)




## Project Screenshots

### 1. Network Configuration

Configured a static IPv4 address on Ubuntu and successfully verified connectivity with Kali Linux.

![Network Configuration](screenshots/01-network-configuration.png)

### 2. Network Connectivity Testing

Validated communication between Kali Linux and Ubuntu with 0% packet loss.

![Connectivity Test](screenshots/02-connectivity-test.png)

### 3. Normal ICMP Traffic Capture

Captured normal ICMP echo requests and replies using Wireshark.

![Normal Traffic Capture](screenshots/03-normal-traffic-capture.png)

### 4. Normal Traffic Detection

The Python detection script identified a peak of 10 ICMP requests, which remained below the configured threshold of 15 requests within 10 seconds.

![Normal Traffic Detection](screenshots/05-normal-traffic-detection.png)

### 5. Controlled High-Volume Traffic Simulation

Generated higher-volume ICMP traffic inside the isolated virtual laboratory to validate the detection mechanism.

![High Volume Traffic](screenshots/06-high-volume-traffic.png)

### 6. Network Traffic Investigation

Analyzed the captured packets using Wireshark to identify ICMP echo requests originating from the test machine.

![Wireshark Investigation](screenshots/07-wireshark-investigation.png)

### 7. Final Python Detection Results

The Python script successfully differentiated normal traffic from anomalous traffic and generated a security alert.

- Normal traffic: 10 requests — NORMAL
- High-volume traffic: 25 requests — ALERT
- Detection threshold: 15 requests in 10 seconds

![Final Detection Results](screenshots/08-final-detection-results.png)



## Usage

### Prerequisites

- Python 3
- No external Python packages required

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

### Analysis Reports

- [Normal Traffic Report](reports/normal_analysis.txt)
- [Security Alert Report](reports/alert_analysis.txt)

### Source Code

- [Python SOC Detection Script](soc_detection.py)

### Network Traffic Datasets

- [Normal Traffic Dataset](data/normal_traffic.csv)
- [High-Volume Traffic Dataset](data/high_volume_traffic.csv)
