import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("stud_data.csv")

# Display first 5 records
print(df.head())

# Dataset information
print(df.info())

# Statistical summary
print(df.describe())
print("Average Marks:", df["Final_Marks"].mean())

print("Maximum Marks:", df["Final_Marks"].max())

print("Minimum Marks:", df["Final_Marks"].min())

print("Median Marks:", df["Final_Marks"].median())

print("Standard Deviation:",
      df["Final_Marks"].std())
plt.hist(df["Final_Marks"], bins=5,
         edgecolor="black")

plt.title("Distribution of Final Marks")
plt.xlabel("Final Marks")
plt.ylabel("Number of Students")

plt.show()

sns.boxplot(y=df["Final_Marks"])

plt.title("Final Marks Distribution")
plt.ylabel("Marks")

plt.show()

plt.scatter(df["Attendance"],
            df["Final_Marks"])

plt.title("Attendance vs Final Marks")
plt.xlabel("Attendance (%)")
plt.ylabel("Final Marks")

plt.show()
result = df["Attendance"].corr(
    df["Final_Marks"]
)

print("Correlation:", result)
result = df["Attendance"].corr(
    df["Final_Marks"]
)

print("Correlation:", result)
sns.regplot(
    data=df,
    x="Study_Hours",
    y="Final_Marks"
)

plt.title("Study Hours vs Final Marks")
plt.show()
numeric_data = df.select_dtypes(
    include="number"
)

correlation = numeric_data.corr()

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Student Performance Correlation")
plt.show()
sns.pairplot(
    df,
    vars=[
        "Attendance",
        "Study_Hours",
        "Assignment_Marks",
        "Final_Marks"
    ],
    hue="Gender"
)

plt.show()
sns.scatterplot(
    data=df,
    x="Study_Hours",
    y="Final_Marks",
    hue="Gender",
    size="Attendance",
    sizes=(40, 300)
)

plt.title(
    "Study Hours, Final Marks and Attendance"
)

plt.show()
