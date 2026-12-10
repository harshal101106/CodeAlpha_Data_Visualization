
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("Student_Performance_EDA_Dataset.csv")

print("\nDATASET")
print(df.head())

print("\nDATASET INFORMATION")
print(df.info())

print("\nDATASET SHAPE")
print(df.shape)

print("\nSTATISTICAL SUMMARY")
print(df.describe())

df["Total_Marks"] = (
    df["Math_Marks"] +
    df["Science_Marks"] +
    df["English_Marks"]
)

df["Average_Marks"] = df["Total_Marks"] / 3

print("\nSTUDENT PERFORMANCE")
print(df[["Student_ID", "Total_Marks", "Average_Marks"]])

print("\nSUBJECT AVERAGE MARKS")
print(df[["Math_Marks", "Science_Marks", "English_Marks"]].mean())

plt.figure(figsize=(8, 5))
plt.hist(df["Average_Marks"], bins=5, edgecolor="black")
plt.title("Student Average Marks Distribution")
plt.xlabel("Average Marks")
plt.ylabel("Number of Students")
plt.savefig("average_marks_histogram.png")
plt.show()

subjects = ["Math_Marks", "Science_Marks", "English_Marks"]
average_marks = df[subjects].mean()

plt.figure(figsize=(8, 5))
plt.bar(["Math", "Science", "English"], average_marks)
plt.title("Average Marks by Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.savefig("subject_average_bar_chart.png")
plt.show()

plt.figure(figsize=(8, 5))
plt.scatter(df["Study_Hours_Per_Day"], df["Average_Marks"])
plt.title("Study Hours vs Average Marks")
plt.xlabel("Study Hours Per Day")
plt.ylabel("Average Marks")
plt.savefig("study_hours_scatter_plot.png")
plt.show()

plt.figure(figsize=(8, 5))
sns.boxplot(data=df[subjects])
plt.title("Marks Distribution by Subject")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.savefig("subject_marks_boxplot.png")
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
plt.title("Student Performance Heatmap")
plt.savefig("student_performance_heatmap.png")
plt.show()

print("\nDATA VISUALIZATION COMPLETED SUCCESSFULLY")
