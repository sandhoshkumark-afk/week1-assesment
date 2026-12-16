import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("../data/employees.csv")

print("Employee Data:")
display(df.head())

print("Total Employees:", len(df))

print("Dataset Information:")

df.info()

print("\nStatistical Description:")

display(df.describe())

high_earners = df[df["salary"] > 50000]

print("Employees earning above 50000:")

display(high_earners)

department_summary = df.groupby("department").agg(
    headcount=("id", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
).reset_index()

display(department_summary)

marks = np.array([
    [80, 75, 90],
    [65, 70, 85],
    [90, 95, 88],
    [55, 60, 70]
])

print("Shape:", marks.shape)

print("Student averages:", np.mean(marks, axis=1))

print("Subject averages:", np.mean(marks, axis=0))

print("Grace marks:")
print(marks + 5)

weights = np.array([0.4, 0.3, 0.3])

print("Weighted scores:")
print(np.dot(marks, weights))

%timeit df["salary"].mean()

plt.figure(figsize=(8, 5))

plt.bar(
    department_summary["department"],
    department_summary["headcount"],
    color="skyblue",
    label="Employee Count"
)

plt.title("Employee Headcount by Department")
plt.xlabel("Department")
plt.ylabel("Number of Employees")
plt.legend()

plt.show()
