
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


# ==========================================
# 1. CREATE STUDENT DATASET
# ==========================================

data = {
    "Name": [
        "Rahul", "Priya", "Amit", "Sneha",
        "Rohit", "Neha", "Karan", "Pooja"
    ],

    "Maths": [85, 90, 35, 95, 70, 80, 45, 88],

    "Science": [90, 85, 40, 92, 65, 75, 50, 90],

    "English": [78, 95, 30, 88, 75, 85, 55, 92],

    "Study_Hours": [4, 6, 2, 8, 3, 5, 2, 7]
}

df = pd.DataFrame(data)

print("STUDENT DATASET")
print(df)


# ==========================================
# 2. DATA ANALYSIS USING PANDAS AND NUMPY
# ==========================================

# Calculate total marks
df["Total"] = df[["Maths", "Science", "English"]].sum(axis=1)

# Calculate average marks
df["Average"] = df[["Maths", "Science", "English"]].mean(axis=1)

# Check pass or fail
# Minimum 40 marks required in every subject

df["Result"] = np.where(
    (df[["Maths", "Science", "English"]] >= 40).all(axis=1),
    "Pass",
    "Fail"
)

print("\nSTUDENT PERFORMANCE")
print(df)

# Display average marks
print("\nClass Average:", df["Average"].mean())

# Display highest scorer
topper = df.loc[df["Average"].idxmax()]

print("\nTopper:", topper["Name"])
print("Topper Average:", topper["Average"])


# ==========================================
# 3. SEABORN CONFIGURATION
# ==========================================

sns.set_theme(style="whitegrid")

# ==========================================
# 4. BAR PLOT - STUDENT PERFORMANCE
# ==========================================

plt.figure(figsize=(9, 5))

sns.barplot(
    data=df,
    x="Name",
    y="Average",
    hue="Result"
)

plt.title("Student Average Performance")
plt.xlabel("Students")
plt.ylabel("Average Marks")

plt.tight_layout()
plt.show()


# ==========================================
# 5. HISTOGRAM - MARKS DISTRIBUTION
# ==========================================

plt.figure(figsize=(8, 5))

sns.histplot(
    data=df,
    x="Average",
    bins=5,
    kde=True
)

plt.title("Student Marks Distribution")
plt.xlabel("Average Marks")
plt.ylabel("Number of Students")

plt.tight_layout()
plt.show()


# ==========================================
# 6. BOXPLOT - SUBJECT-WISE ANALYSIS
# ==========================================

plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df[["Maths", "Science", "English"]]
)

plt.title("Subject-wise Marks Distribution")
plt.xlabel("Subjects")
plt.ylabel("Marks")

plt.tight_layout()
plt.show()


# ==========================================
# 7. SCATTER PLOT - STUDY HOURS VS MARKS
# ==========================================

plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x="Study_Hours",
    y="Average",
    hue="Result",
    s=100
)

plt.title("Study Hours vs Student Performance")
plt.xlabel("Study Hours")
plt.ylabel("Average Marks")

plt.tight_layout()
plt.show()


# ==========================================
# 8. COUNT PLOT - PASS AND FAIL STUDENTS
# ==========================================

plt.figure(figsize=(6, 5))

sns.countplot(
    data=df,
    x="Result"
)

plt.title("Pass and Fail Student Count")
plt.xlabel("Result")
plt.ylabel("Number of Students")

plt.tight_layout()
plt.show()


# ==========================================
# 9. HEATMAP - CORRELATION ANALYSIS
# ==========================================

plt.figure(figsize=(8, 6))

correlation = df[
    ["Maths", "Science", "English", "Study_Hours", "Average"]
].corr()

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Student Performance Correlation")

plt.tight_layout()
plt.show()
