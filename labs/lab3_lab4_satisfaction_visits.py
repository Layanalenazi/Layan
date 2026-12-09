"""Day 3 - Lab 3 & 4: Satisfaction, visits, bilingual chart"""
try:
    display
except NameError:
    def display(x):
        print(x)

# --------------------------------------------------
# Code 1 — Repair Misleading Charts
# --------------------------------------------------
import matplotlib.pyplot as plt

# Settings
years = ["2023", "2024", "2025"]
satisfaction = [4.32, 4.36, 4.27]
wrong_start = 4.2
wrong_end = 4.4
correct_start = 0
max_score = 5
title1 = "Misleading Chart"
title2 = "Corrected Chart"
x_label = "Year"
y_label = "Average Patient Satisfaction"
color = "seagreen"

# Visualization
fig, ax = plt.subplots(1, 2, figsize=(12, 5))
ax[0].bar(years, satisfaction, color=color)
ax[0].set_ylim(wrong_start, wrong_end)
ax[0].set_title(title1)
ax[1].bar(years, satisfaction, color=color)
ax[1].set_ylim(correct_start, max_score)
ax[1].set_title(title2)
for chart in ax:
    chart.set_xlabel(x_label)
    chart.set_ylabel(y_label)
    chart.bar_label(chart.containers[0],
                    fmt="%.2f", padding=3)
plt.tight_layout()
plt.show()

# --------------------------------------------------
# Code 2 — Running Total & Time Periods
# --------------------------------------------------
import pandas as pd
import matplotlib.pyplot as plt

# Settings
years = ["2023", "2024", "2025"]
visitors = [412000, 398000, 385000]
title1 = "Running Total"
title2 = "Patient Visits per Year"
x_label = "Year"
y_label = "Number of Patient Visits"
color1 = "teal"
color2 = "crimson"

# Calculate Running Total
total = pd.Series(visitors).cumsum()

# Visualization
fig, ax = plt.subplots(1, 2, figsize=(12, 5))
ax[0].plot(years, total, marker="s",
           color=color1)
ax[0].set_title(title1)
ax[1].plot(years, visitors, marker="D",
           color=color2)
ax[1].set_title(title2)
for chart, values in zip(ax, [total, visitors]):
    chart.set_xlabel(x_label)
    chart.set_ylabel(y_label)
    chart.set_ylim(0, max(values) * 1.2)
    for i, value in enumerate(values):
        chart.annotate(f"{value:,}", (i, value),
                       xytext=(0, 10),
                       textcoords="offset points",
                       ha="center")
plt.tight_layout()
plt.show()

# --------------------------------------------------
# Code 3 — Safe Colours & Bilingual Chart
# --------------------------------------------------
import matplotlib.pyplot as plt
import arabic_reshaper
from bidi.algorithm import get_display

# Settings
years = ["2023", "2024", "2025"]
names_en = ["Hospitals", "Clinics", "Health Centers", "Emergency"]
names_ar = ["المستشفيات", "العيادات", "المراكز الصحية", "الطوارئ"]
visitors = [
    [412, 398, 385],
    [310, 335, 360],
    [150, 170, 195],
    [220, 235, 250]
]
colors = ["#005AB5", "#DC3220", "#009E73", "#8E44AD"]
markers = ["P", "X", "v", "*"]
title_en = "Patients by Facility Type"
title_ar = "المرضى حسب نوع المنشأة الصحية"
x_en, x_ar = "Year", "السنة"
y_en, y_ar = "Patients (Thousands)", "عدد المرضى بالآلاف"

# Arabic Text
def ar(text):
    return get_display(arabic_reshaper.reshape(text))

# Visualization
def draw_chart(language):
    arabic = language == "ar"
    names = names_ar if arabic else names_en
    plt.figure(figsize=(10, 4))
    for i, values in enumerate(visitors):
        plt.plot(years, values,
                 color=colors[i],
                 marker=markers[i],
                 label=ar(names[i]) if arabic else names[i])
    plt.title(ar(title_ar) if arabic else title_en)
    plt.xlabel(ar(x_ar) if arabic else x_en)
    plt.ylabel(ar(y_ar) if arabic else y_en)
    if arabic:
        plt.gca().yaxis.tick_right()
        plt.gca().yaxis.set_label_position("right")
    plt.ylim(0, max(map(max, visitors)) * 1.2)
    plt.legend()
    plt.tight_layout()
    plt.show()

draw_chart("en")
draw_chart("ar")

