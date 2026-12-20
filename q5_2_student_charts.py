# Name: sazia parveen
# Roll Number: Ru-25-11319
# Unit: 5
# Question: 5.2 - Multi-Chart Student Performance Report

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

SUBJECTS = ["Maths", "Physics", "Chemistry", "English", "Computer"]

rng = np.random.default_rng(seed=42)
df = pd.DataFrame(rng.integers(30, 100, size=(24, 5)), columns=SUBJECTS)
df.insert(0, "Name", [f"Student_{i:02d}" for i in range(1, 25)])

df["Total"] = df[SUBJECTS].sum(axis=1)
df["Percentage"] = df["Total"] / (len(SUBJECTS) * 100) * 100


def grade(p):
    if p >= 80:
        return "A"
    if p >= 70:
        return "B"
    if p >= 60:
        return "C"
    if p >= 50:
        return "D"
    return "F"


df["Grade"] = df["Percentage"].apply(grade)
subject_avg = df[SUBJECTS].mean().round(2)
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"]).dropna()

print(df.to_string(index=False))
print("\nSubject averages:\n", subject_avg)
print("\nGrade distribution:\n", grade_counts)

# ---- (a) Bar chart ----
colors = ["#4C78A8", "#F58518", "#54A24B", "#E45756", "#72B7B2"]
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(SUBJECTS, subject_avg, color=colors, label="Average marks")
for bar in bars:
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.8,
            f"{bar.get_height():.1f}", ha="center", fontsize=10)
ax.set_title("Average Marks per Subject", fontsize=14, fontweight="bold")
ax.set_xlabel("Subject")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 100)
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig("bar_chart.png", dpi=300)
plt.close(fig)

# ---- (b) Pie chart ----
fig, ax = plt.subplots(figsize=(7, 7))
explode = [0.0] * len(grade_counts)
explode[int(np.argmax(grade_counts.values))] = 0.1      # explode top slice
wedges, texts, autotexts = ax.pie(
    grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%",
    explode=explode, startangle=90, shadow=True,
    colors=["#54A24B", "#4C78A8", "#F58518", "#B279A2", "#E45756"][:len(grade_counts)])
ax.set_title("Grade Distribution", fontsize=14, fontweight="bold")
ax.legend(wedges, [f"Grade {g}" for g in grade_counts.index], title="Grades",
          loc="center left", bbox_to_anchor=(1, 0.5))
fig.tight_layout()
fig.savefig("pie_chart.png", dpi=300)
plt.close(fig)

# ---- (c) Histogram ----
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#4C78A8", edgecolor="white", label="Students")
ax.axvline(df["Percentage"].mean(), color="red", linestyle="--",
           label=f"Mean = {df['Percentage'].mean():.1f}%")
ax.set_title("Distribution of Overall Percentages", fontsize=14, fontweight="bold")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of Students")
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig("histogram.png", dpi=300)
plt.close(fig)

print("\nSaved: bar_chart.png, pie_chart.png, histogram.png")