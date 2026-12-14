import csv
import random
import os
from datetime import datetime, timedelta

random.seed(42)

countries = ["India", "USA", "UK", "Germany", "Canada"]

users = ["admin", "user01", "user02", "employee01", "employee02"]

normal_ips = [
    "192.168.1.10",
    "192.168.1.20",
    "10.0.0.15",
    "172.16.0.5"
]

suspicious_ips = [
    "203.0.113.10",
    "203.0.113.20",
    "198.51.100.15"
]

country_by_ip = {
    "203.0.113.10": "USA",
    "203.0.113.20": "Germany",
    "198.51.100.15": "UK"
}

start_date = datetime(2026, 1, 1)
records = []

# Generate normal login activity
for i in range(1000):
    ip = random.choice(normal_ips)

    status = random.choices(
        ["Success", "Failed"],
        weights=[80, 20]
    )[0]

    records.append({
        "login_id": i + 1,
        "timestamp": start_date + timedelta(
            days=random.randint(0, 29),
            hours=random.randint(0, 23),
            minutes=random.randint(0, 59)
        ),
        "username": random.choice(users),
        "source_ip": ip,
        "country": random.choice(countries),
        "login_status": status,
        "failure_reason": "" if status == "Success" else "Invalid password"
    })

# Generate suspicious login attempts
login_id = 1001

for ip in suspicious_ips:
    for i in range(50):
        records.append({
            "login_id": login_id,
            "timestamp": start_date + timedelta(
                days=random.randint(0, 29),
                hours=random.randint(0, 23),
                minutes=random.randint(0, 59)
            ),
            "username": "admin",
            "source_ip": ip,
            "country": country_by_ip[ip],
            "login_status": "Failed",
            "failure_reason": "Invalid password"
        })

        login_id += 1

# Shuffle records
random.shuffle(records)

# Format timestamps
for record in records:
    record["timestamp"] = record["timestamp"].strftime(
        "%Y-%m-%d %H:%M:%S"
    )

# Get project folder
project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# Create Data folder
data_folder = os.path.join(project_folder, "Data")
os.makedirs(data_folder, exist_ok=True)

# Save CSV file
file_path = os.path.join(data_folder, "login_logs.csv")

with open(file_path, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=records[0].keys()
    )

    writer.writeheader()
    writer.writerows(records)

print("Dataset created successfully!")
print("Total login records:", len(records))
print("File saved at:", file_path)