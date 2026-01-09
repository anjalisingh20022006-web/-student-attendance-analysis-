import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load Kaggle Attendance CSV
df = pd.read_csv("C:\\Users\\Anjli\\Downloads\\archive (1)\\2018-2019_Daily_Attendance_20240429.csv")

print("Raw Dataset \n")
print(df.head())

# Dataset Information
print("Dataset Info \n")
print(df.info())

# Check Missing Values
print("Missing Values \n")
print(df.isnull().sum())

# Data Cleaning (Fill missing values with 0)
df.fillna(0, inplace=True)

# Remove unnecessary column
if "Released" in df.columns:
    df.drop("Released", axis=1, inplace=True)

print(" Cleaned Data\n")
print(df.head())

# Column Creation: Attendance Percentage
df["Attendance_Percentage"] = (df["Present"] / df["Enrolled"]) * 100

# Categorize Attendance (Logical Conditions)
conditions = [df["Attendance_Percentage"] >= 75,
    (df["Attendance_Percentage"] >= 50) & (df["Attendance_Percentage"] < 75),
    df["Attendance_Percentage"] < 50]

choices = ["Good", "Average", "Poor"]
df["Category"] = np.select(conditions, choices,default="poor")

# Attendance Distribution
attendance_count = (df["Category"]
    .value_counts()
    .reindex(["Good", "Average", "Poor"], fill_value=0))

print("\n--- Attendance Distribution ---\n")
print(attendance_count)

# Bar Chart – Attendance Distribution
plt.figure()
plt.bar(attendance_count.index, attendance_count.values)
plt.xlabel("Category")
plt.ylabel("Number of Days")
plt.title("Attendance Distribution (Bar Chart)")
plt.show()

# Pie Chart – Attendance Distribution
plt.figure()
plt.pie(
    attendance_count,
    labels=attendance_count.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Attendance Distribution (Pie Chart)")
plt.show()
