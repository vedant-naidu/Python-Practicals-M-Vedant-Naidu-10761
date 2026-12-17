# Name        : M Vedant Naidu
# Roll Number : RU-25-10761
# Unit        : 5
# Question    : 5.2 - Multi-Chart Student Performance Report

import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

FOLDER = os.path.dirname(os.path.abspath(__file__))
subjects = ["Maths", "Physics", "Python", "English", "AI"]

names = ["Aarav", "Diya", "Rohan", "Sneha", "Karan", "Meera", "Arjun", "Pooja",
         "Vikas", "Ishita", "Nikhil", "Riya", "Aditya", "Kavya", "Manish",
         "Nisha", "Harsh", "Tanya", "Yash", "Simran", "Deepak", "Anjali"]

# Generate marks: each student has an ability level plus variation per subject
rng = np.random.default_rng(42)
ability = rng.integers(40, 91, size=(len(names), 1))
marks = np.clip(ability + rng.integers(-8, 11, size=(len(names), 5)), 0, 100)

df = pd.DataFrame(marks, columns=subjects)
df.insert(0, "Name", names)


def grade(percentage):
    if percentage >= 85:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 55:
        return "C"
    elif percentage >= 40:
        return "D"
    return "F"


df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)
df["Grade"] = df["Percentage"].apply(grade)

averages = df[subjects].mean()
grade_counts = df["Grade"].value_counts().sort_index()
print(df.to_string(index=False))
print("\nSubject averages:\n", averages.round(2))
print("\nGrade distribution:\n", grade_counts)

# (a) Bar chart of subject averages
plt.figure(figsize=(9, 5))
colors = ["#4e79a7", "#f28e2b", "#59a14f", "#e15759", "#b07aa1"]
bars = plt.bar(subjects, averages, color=colors)
plt.bar_label(bars, fmt="%.1f", padding=3)
plt.title("Average Marks per Subject")
plt.xlabel("Subject")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.legend(bars, subjects, ncol=5, loc="upper center")
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.tight_layout()
plt.savefig(os.path.join(FOLDER, "bar_chart.png"), dpi=300)
plt.close()

# (b) Pie chart of grade distribution, largest slice exploded
plt.figure(figsize=(7, 6))
explode = [0.1 if count == grade_counts.max() else 0 for count in grade_counts]
wedges, *_ = plt.pie(grade_counts, labels=grade_counts.index, explode=explode,
                     autopct="%1.1f%%", startangle=90)
plt.title("Grade Distribution")
plt.legend(wedges, grade_counts.index, title="Grade", loc="upper left")
plt.tight_layout()
plt.savefig(os.path.join(FOLDER, "pie_chart.png"), dpi=300)
plt.close()

# (c) Histogram of overall percentages
plt.figure(figsize=(9, 5))
plt.hist(df["Percentage"], bins=range(30, 101, 10), color="#4e79a7",
         edgecolor="black", label="Students")
plt.title("Distribution of Overall Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.tight_layout()
plt.savefig(os.path.join(FOLDER, "histogram.png"), dpi=300)
plt.close()

print("\nCharts saved: bar_chart.png, pie_chart.png, histogram.png")