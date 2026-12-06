import pandas as pd

# Load Dataset
data = pd.read_csv("students.csv")

# Display Dataset
print("Students Dataset:")
print(data)

# Display First 5 Records
print("\nFirst 5 Records:")
print(data.head())

# Dataset Information
print("\nDataset Information:")
data.info()

# Check Missing Values
print("\nMissing Values:")
print(data.isnull().sum())

# Statistical Summary
print("\nStatistical Summary:")
print(data.describe())

# Calculate Average Marks
data["Average"] = data[["Math", "Science", "English"]].mean(axis=1)

# Display Student Average
print("\nStudent Average Marks:")
print(data[["Student", "Average"]])

# Find Topper
topper = data.loc[data["Average"].idxmax()]

print("\nTopper Student:")
print(topper["Student"])
print("Average Marks:", round(topper["Average"], 2))

import matplotlib.pyplot as plt

# Student Average Marks Bar Chart
plt.figure(figsize=(10, 5))

plt.bar(data["Student"], data["Average"])

plt.title("Student Average Marks")
plt.xlabel("Students")
plt.ylabel("Average Marks")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("student_average.png")
plt.show()

# Correlation Analysis
correlation = data[["Math", "Science", "English"]].corr()

print("\nSubject Correlation:")
print(correlation)

import seaborn as sns

# Correlation Heatmap
plt.figure(figsize=(7, 5))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm"
)

plt.title("Subject Correlation Heatmap")
plt.tight_layout()

plt.savefig("correlation_heatmap.png")
plt.show()