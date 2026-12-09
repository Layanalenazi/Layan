"""Complaint rates, departments and publication rules"""
try:
    display
except NameError:
    def display(x):
        print(x)

# --------------------------------------------------
# Complaint Rates — Healthcare Facilities
# --------------------------------------------------
# --------------------------------------------------
# Code 1 — Data Preparation & Ranking
# --------------------------------------------------
import pandas as pd

# Settings
facilities = [
    "Central Hospital", "Northern Hospital", "Eastern Hospital",
    "Al-Rawdah Center", "Al-Wadi Center", "Maternity Hospital",
    "Childrens Hospital", "Dental Center", "Al-Nakheel Center"
]
complaint_counts = [
    420, 300, 260, 190, 175, 160, 140, 110, 95
]
patient_counts = [
    70000, 45000, 52000, 14000, 36000,
    30000, 9800, 22000, 28000
]
top_n = 9
ascending = False

# Prepare Data
complaints = pd.DataFrame({
    "facility": facilities,
    "complaints": complaint_counts
})
patients = pd.DataFrame({
    "facility": facilities,
    "patients": patient_counts
})

# Join Data
data = complaints.merge(patients, on="facility")

# Ranking
result = data.sort_values(
    "complaints", ascending=ascending
)

# Results
print("Total Facilities:", len(data))
print("Total Complaints:", data["complaints"].sum())
display(result.head(top_n))

# --------------------------------------------------
# Code 2 — Complaint Rates & Ranking
# --------------------------------------------------
import matplotlib.pyplot as plt

# Settings
base = 1000
top_n = 9

# Calculate Complaint Rate
data["rate"] = (
    data["complaints"] / data["patients"]
) * base

# Ranking
by_count = data.nlargest(top_n, "complaints")
by_rate = data.nlargest(top_n, "rate")

# Visualization
plt.figure(figsize=(14, 5))

plt.subplot(1, 2, 1)
plt.barh(by_count["facility"], by_count["complaints"],
         color="steelblue")
plt.gca().invert_yaxis()
plt.title("Ranking by Complaint Count")
plt.xlabel("Number of Complaints")

plt.subplot(1, 2, 2)
plt.barh(by_rate["facility"], by_rate["rate"],
         color="orange")
plt.gca().invert_yaxis()
plt.title("Ranking by Complaint Rate")
plt.xlabel(f"Complaints per {base} Patients")

plt.tight_layout()
plt.show()

# --------------------------------------------------
# Code 3 — Rates by Facility and Department
# --------------------------------------------------
import pandas as pd
import matplotlib.pyplot as plt

# Settings
selected_facility = "Childrens Hospital"
departments = ["Emergency", "Outpatient", "Inpatient", "Pharmacy", "Radiology"]
complaint_counts = [48, 41, 30, 9, 12]
patient_counts = [2400, 3500, 900, 1500, 1500]
base = 1000

# Prepare Data
department_data = pd.DataFrame({
    "facility": selected_facility,
    "department": departments,
    "complaints": complaint_counts,
    "patients": patient_counts
})

# Calculate Rate
department_data["rate"] = (
    department_data["complaints"] /
    department_data["patients"]
) * base

result = department_data.sort_values(
    "rate", ascending=False
)
display(result.round(1))

# Visualization
bars = plt.bar(
    result["department"],
    result["rate"],
    color="steelblue"
)
plt.bar_label(bars, fmt="%.1f", padding=3)
plt.title(f"Complaint Rates - {selected_facility}")
plt.xlabel("Department")
plt.ylabel(f"Complaints per {base} Patients")
plt.ylim(0, result["rate"].max() * 1.2)
plt.show()

# --------------------------------------------------
# Code 4 — Publication Rules
# --------------------------------------------------
import numpy as np

# Settings
min_complaints = 10
min_patients = 1000

# Publication Rules
published = department_data.copy()
allowed = (
    (published["complaints"] >= min_complaints) &
    (published["patients"] >= min_patients)
)

published["status"] = np.where(
    allowed, "Published", "Withheld"
)
published["published_rate"] = (
    published["rate"].where(allowed)
)

# Results
display(published[
    ["department", "complaints", "patients",
     "published_rate", "status"]
].round(1))

print("Published:", allowed.sum())
print("Withheld:", (~allowed).sum())

