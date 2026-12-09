"""Day 3 - Lab 2: Weekly complaints (shared vs free scales)"""
try:
    display
except NameError:
    def display(x):
        print(x)

# --------------------------------------------------
# Day 3 — Lab 2
# --------------------------------------------------
# --------------------------------------------------
# Code 1 — Crowded Chart
# --------------------------------------------------
import pandas as pd
import matplotlib.pyplot as plt

# Data
weeks = ["W1", "W2", "W3", "W4", "W5", "W6", "W7", "W8", "W9", "W10", "W11", "W12"]

complaints = pd.DataFrame({
    "Central Hospital": [90, 95, 100, 105, 110, 120, 135, 128, 112, 104, 98, 92],
    "Northern Hospital": [60, 62, 65, 70, 74, 78, 82, 80, 72, 66, 63, 61],
    "Childrens Hospital": [20, 22, 25, 30, 36, 44, 52, 46, 34, 26, 22, 20],
    "Dental Center": [15, 14, 14, 13, 12, 12, 11, 11, 12, 13, 14, 15],
    "Al-Nakheel Center": [6, 7, 8, 9, 10, 12, 14, 15, 17, 19, 21, 23]
}, index=weeks)

# Settings
line_width = 3
chart_title = "Weekly complaints by healthcare facility"
x_label = "Week"
y_label = "Complaints per week"

# Chart
complaints.plot(figsize=(10, 5), linewidth=line_width)
plt.title(chart_title)
plt.xlabel(x_label)
plt.ylabel(y_label)
plt.ylim(bottom=0)
plt.legend(title="Facility")
plt.tight_layout()
plt.show()

# --------------------------------------------------
# Code 2 — Shared Scales
# --------------------------------------------------
import matplotlib.pyplot as plt

# Settings
chart_color = "seagreen"
line_width = 3
shared_scale = True
chart_title = "Weekly complaints - Shared Scales"
x_label = "Week"
y_label = "Complaints per week"

# Chart
fig, axes = plt.subplots(
    1, len(complaints.columns),
    figsize=(15, 4),
    sharey=shared_scale
)

for ax, facility in zip(axes, complaints.columns):
    ax.plot(complaints.index, complaints[facility],
            color=chart_color, linewidth=line_width)
    ax.set_title(facility)
    ax.set_xlabel(x_label)
    ax.set_ylim(bottom=0)
    ax.set_xticks([0, 5, 11])

axes[0].set_ylabel(y_label)
fig.suptitle(chart_title)
plt.tight_layout()
plt.show()

# --------------------------------------------------
# Code 3 — Free Scales
# --------------------------------------------------
import matplotlib.pyplot as plt

# Settings
chart_color = "firebrick"
line_width = 3
shared_scale = False
chart_title = "Weekly complaints - Free Scales"
x_label = "Week"
y_label = "Complaints per week"

# Chart
axes = complaints.plot(
    subplots=True,
    layout=(1, len(complaints.columns)),
    sharey=shared_scale,
    figsize=(25, 5),
    color=chart_color,
    linewidth=line_width,
    marker="o",
    legend=False,
    ylim=(0, None),
    xticks=range(len(complaints.index)),
    rot=0
)

for ax, facility in zip(axes.flatten(), complaints.columns):
    ax.set_title(facility)
    ax.set_xlabel(x_label)

axes.flatten()[0].set_ylabel(y_label)
plt.suptitle(chart_title)
plt.tight_layout()
plt.show()

