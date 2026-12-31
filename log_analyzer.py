import re
import csv
from collections import Counter

log_file = "auth.log"

failed_attempts = Counter()

with open(log_file, "r") as file:
    for line in file:
        if "Failed password" in line:
            ip = re.search(r"from (\d+\.\d+\.\d+\.\d+)", line)

            if ip:
                failed_attempts[ip.group(1)] += 1

print("CYBERSECURITY LOG ANALYZER")
print("--------------------------")

for ip, count in failed_attempts.items():

    if count >= 3:
        risk = "HIGH"
    else:
        risk = "LOW"

    print(f"IP Address: {ip}")
    print(f"Failed Attempts: {count}")
    print(f"Risk Level: {risk}")
    print("--------------------------")

with open("security_report.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow(["IP Address", "Failed Attempts", "Risk Level"])

    for ip, count in failed_attempts.items():

        risk = "HIGH" if count >= 3 else "LOW"

        writer.writerow([ip, count, risk])

print("Security report generated successfully!")