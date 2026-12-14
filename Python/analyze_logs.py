
import pandas as pd
import os

# Locate the dataset
project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

data_path = os.path.join(
    project_folder, "Data", "login_logs.csv"
)

# Load dataset
df = pd.read_csv(data_path)

# Convert timestamp
df["timestamp"] = pd.to_datetime(df["timestamp"])

print("\n===== DATASET OVERVIEW =====")
print("Total login records:", len(df))
print("\nDataset information:")
print(df.info())

# Login status analysis
print("\n===== LOGIN STATUS =====")
print(df["login_status"].value_counts())

# Failed login analysis
failed_logins = df[df["login_status"] == "Failed"]

print("\nTotal failed logins:", len(failed_logins))

# Successful login analysis
successful_logins = df[df["login_status"] == "Success"]

print("Total successful logins:", len(successful_logins))

# Suspicious IP analysis
print("\n===== FAILED LOGINS BY IP =====")
print(
    failed_logins["source_ip"]
    .value_counts()
    .head(10)
)

# Country analysis
print("\n===== FAILED LOGINS BY COUNTRY =====")
print(failed_logins["country"].value_counts())

# Username analysis
print("\n===== FAILED LOGINS BY USERNAME =====")
print(failed_logins["username"].value_counts())

# Hourly login analysis
df["hour"] = df["timestamp"].dt.hour

print("\n===== LOGIN ACTIVITY BY HOUR =====")
print(df.groupby("hour").size().sort_values(ascending=False))

# Save analysis report
report_path = os.path.join(
    project_folder, "Data", "login_analysis_report.csv"
)

failed_logins.to_csv(
    report_path,
    index=False
)

print("\nAnalysis completed successfully!")
print("Report saved at:", report_path)
