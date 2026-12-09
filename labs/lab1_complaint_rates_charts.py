"""Day 3 - Lab 1: Complaint rates charts"""
try:
    display
except NameError:
    def display(x):
        print(x)

# --------------------------------------------------
# Day 3 — Lab 1
# --------------------------------------------------
# --------------------------------------------------
# Code 1 — Basic Chart
# --------------------------------------------------
import matplotlib.pyplot as plt

# Data
facilities = ["Childrens Hospital", "Al-Rawdah Center", "Central Hospital", "Northern Hospital", "Eastern Hospital", "Maternity Hospital", "Al-Wadi Center", "Dental Center", "Al-Nakheel Center"]

rates = [13.8, 11.4, 6.7, 6.3, 5.9, 5.5, 5.1, 5.0, 4.2]

# Settings
chart_color = "steelblue"
point_size = 100
chart_title = "Healthcare Facilities - Complaint Rates"
x_label = "Complaints per 1,000 Patients"
y_label = "Healthcare Facilities"

# Chart
plt.figure(figsize=(9, 5))
plt.scatter(rates, facilities, color=chart_color, s=point_size)

for facility, rate in zip(facilities, rates):
    plt.text(rate + 0.3, facility, str(rate), va="center")

plt.xlim(0, max(rates) + 2)
plt.xlabel(x_label)
plt.ylabel(y_label)
plt.title(chart_title)
plt.show()

# --------------------------------------------------
# Code 2 — Sorting, Scales and Titles
# --------------------------------------------------
import pandas as pd
import matplotlib.pyplot as plt

# Settings
ascending = False
chart_color = "steelblue"
point_size = 100
chart_title = "Complaints per thousand patients by facility"
x_label = "Complaints per thousand patients, 2023 to 2025"
y_label = "Healthcare Facilities"

# Sorting
data = pd.DataFrame({"facility": facilities, "rate": rates})
data = data.sort_values("rate", ascending=ascending)

# Chart
plt.figure(figsize=(9, 5))
plt.scatter(data["rate"], data["facility"], color=chart_color, s=point_size)

for facility, rate in zip(data["facility"], data["rate"]):
    plt.text(rate + 0.3, facility, str(rate), va="center")

plt.gca().invert_yaxis()
plt.xlim(0, max(rates) + 2)
plt.xlabel(x_label)
plt.ylabel(y_label)
plt.title(chart_title)
plt.tight_layout()
plt.show()

# --------------------------------------------------
# Code 3 — Layered Chart
# --------------------------------------------------
import pandas as pd
import matplotlib.pyplot as plt

# Data
patients = [12000, 18000, 25000, 35000, 100000, 60000, 80000, 15000, 45000]

# Settings
chart_color = "steelblue"
size_factor = 100
chart_title = "Complaints per thousand patients by facility"
x_label = "Complaints per thousand patients, 2023 to 2025"
y_label = "Healthcare Facilities"

data = pd.DataFrame({"facility": facilities, "rate": rates, "patients": patients}).sort_values("rate", ascending=False)

# Chart
plt.figure(figsize=(10, 6))

plt.hlines(data["facility"], 0, data["rate"], color="lightgray")

plt.scatter(data["rate"], data["facility"], s=data["patients"] / size_factor, color=chart_color, alpha=0.7)

for facility, rate in zip(data["facility"], data["rate"]):
    plt.text(rate + 0.5, facility, str(rate), va="center")

plt.gca().invert_yaxis()
plt.xlim(0, max(rates) + 2)
plt.xlabel(x_label)
plt.ylabel(y_label)
plt.title(chart_title)
plt.tight_layout()
plt.show()

# --------------------------------------------------
# Code 4 — Changing the Mark
# --------------------------------------------------
import pandas as pd
import matplotlib.pyplot as plt

# Settings
ascending = False
chart_color = "steelblue"
bar_width = 0.6
chart_title = "Complaints per thousand patients by facility"
x_label = "Complaints per thousand patients, 2023 to 2025"
y_label = "Healthcare Facilities"

# Data
data = pd.DataFrame({"facility": facilities, "rate": rates}).sort_values("rate", ascending=ascending)

# Chart
plt.figure(figsize=(9, 5))

bars = plt.barh(data["facility"], data["rate"], color=chart_color, height=bar_width)

plt.bar_label(bars, fmt="%.1f", padding=5)
plt.gca().invert_yaxis()
plt.xlim(0, max(rates) + 2)
plt.xlabel(x_label)
plt.ylabel(y_label)
plt.title(chart_title)
plt.tight_layout()
plt.show()

