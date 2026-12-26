import csv
import sys
from collections import defaultdict, deque

THRESHOLD = 15
WINDOW = 10

filename = sys.argv[1] if len(sys.argv) > 1 else "data/normal_traffic.csv"

packet_times = defaultdict(deque)
peak_counts = defaultdict(int)

with open(filename, "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        if row["icmp.type"] == "8":

            source_ip = row["ip.src"]
            timestamp = float(row["frame.time_relative"])

            times = packet_times[source_ip]
            times.append(timestamp)

            while times and timestamp - times[0] >= WINDOW:
                times.popleft()

            peak_counts[source_ip] = max(
                peak_counts[source_ip], len(times)
            )

print("=== SOC NETWORK TRAFFIC ANALYSIS ===")
print(f"File: {filename}")
print(f"Threshold: {THRESHOLD} requests in {WINDOW} seconds")

for ip, count in peak_counts.items():
    print(f"\nSource IP: {ip}")
    print(f"Peak ICMP requests: {count}")

    if count >= THRESHOLD:
        print("[ALERT] Unusual ICMP traffic detected!")
    else:
        print("[NORMAL] Traffic below threshold.")
