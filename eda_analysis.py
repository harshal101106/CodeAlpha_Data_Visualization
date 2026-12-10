
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("Student_Performance_EDA_Dataset.csv")

print("\nFIRST 5 ROWS")
print(df.head())

print("\nLAST 5 ROWS")
print(df.tail())

print("\nDATASET INFORMATION")
print(df.info())

print("\nDATASET SHAPE")
print(df.shape)

print("\nSTATISTICAL SUMMARY")
print(df.describe())

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nDUPLICATE VALUES")
print(df.duplicated().sum())

print("\nAVERAGE MARKS")
print("Math Average:", df["Math_Marks"].mean())
print("Science Average:", df["Science_Marks"].mean())
print("English Average:", df["English_Marks"].mean())

print("\nHIGHEST AND LOWEST MARKS")
print("Highest Math Marks:", df["Math_Marks"].max())
print("Lowest Math Marks:", df["Math_Marks"].min())

print("Highest Science Marks:", df["Science_Marks"].max())
print("Lowest Science Marks:", df["Science_Marks"].min())

print("Highest English Marks:", df["English_Marks"].max())
print("Lowest English Marks:", df["English_Marks"].min())

df["Total_Marks"] = (
    df["Math_Marks"] +
    df["Science_Marks"] +
    df["English_Marks"]
)

df["Average_Marks"] = df["Total_Marks"] / 3

print("\nSTUDENT PERFORMANCE")
print(df[["Student_ID", "Total_Marks", "Average_Marks"]])

top_student = df.loc[df["Total_Marks"].idxmax()]

print("\nTOP PERFORMING STUDENT")
print(top_student)

print("\nSTUDY HOURS ANALYSIS")
print(df["Study_Hours_Per_Day"].describe())

plt.figure(figsize=(8, 5))
plt.hist(df["Math_Marks"], bins=5)
plt.title("Math Marks Distribution")
plt.xlabel("Math Marks")
plt.ylabel("Number of Students")
plt.show()

average_marks = [
    df["Math_Marks"].mean(),
    df["Science_Marks"].mean(),
    df["English_Marks"].mean()
]

subjects = ["Math", "Science", "English"]

plt.figure(figsize=(8, 5))
plt.bar(subjects, average_marks)
plt.title("Average Marks by Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.show()

plt.figure(figsize=(8, 5))
plt.scatter(
    df["Study_Hours_Per_Day"],
    df["Average_Marks"]
)

plt.title("Study Hours vs Average Marks")
plt.xlabel("Study Hours Per Day")
plt.ylabel("Average Marks")
plt.show()

plt.figure(figsize=(8, 5))

sns.heatmap(
    df[[
        "Study_Hours_Per_Day",
        "Attendance_Percent",
        "Math_Marks",
        "Science_Marks",
        "English_Marks",
        "Average_Marks"
    ]].corr(),
    annot=True,
    cmap="coolwarm"
)

plt.title("Student Performance Correlation")
plt.show()

print("\nEDA ANALYSIS COMPLETED SUCCESSFULLY")
