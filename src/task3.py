
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# Get the main project folder
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# Employee and department CSV paths
EMPLOYEE_FILE = os.path.join(
    BASE_DIR, "data", "employees.csv"
)

DEPARTMENT_FILE = os.path.join(
    BASE_DIR, "data", "departments.csv"
)

# Chart output folder
CHART_DIR = os.path.join(BASE_DIR, "charts")

os.makedirs(CHART_DIR, exist_ok=True)

print("Project directory:", BASE_DIR)
print("Employee file exists:", os.path.exists(EMPLOYEE_FILE))
print("Department file exists:", os.path.exists(DEPARTMENT_FILE))


# Stop execution if CSV files are missing
if not os.path.exists(EMPLOYEE_FILE):
    raise FileNotFoundError(
        f"Employee file not found: {EMPLOYEE_FILE}"
    )

if not os.path.exists(DEPARTMENT_FILE):
    raise FileNotFoundError(
        f"Department file not found: {DEPARTMENT_FILE}"
    )


print("\n" + "=" * 60)
print("NUMPY - STUDENT MARKS ANALYSIS")
print("=" * 60)

# Create 4 students x 3 subjects array

marks = np.array([
    [80, 75, 90],
    [65, 70, 85],
    [90, 95, 88],
    [55, 60, 70]
])

print("\nMarks Array:")
print(marks)

# Print array shape

print("\nShape:", marks.shape)

# Student averages - axis=1

student_avg = np.mean(marks, axis=1)

print("\nStudent averages:", student_avg)

# Subject averages - axis=0

subject_avg = np.mean(marks, axis=0)

print("\nSubject averages:", subject_avg)

# Add 5 grace marks using broadcasting

grace_marks = marks + 5

print("\nMarks after adding 5 grace marks:")
print(grace_marks)

# Weighted scores using np.dot()

weights = np.array([0.4, 0.3, 0.3])

weighted_scores = np.dot(marks, weights)

print("\nWeighted scores:", weighted_scores)



print("\n" + "=" * 60)
print("PANDAS - EMPLOYEE DATA ANALYSIS")
print("=" * 60)

# Load employee data using absolute path

df = pd.read_csv(EMPLOYEE_FILE)

print("\nEmployee Data:")
print(df.head())

# Dataset information

print("\nDataset Information:")
df.info()

# Statistical description

print("\nStatistical Description:")
print(df.describe())

# loc - select rows using labels

print("\nUsing loc:")
print(df.loc[0:2, ["name", "department", "salary"]])

# iloc - select rows using positions

print("\nUsing iloc:")
print(df.iloc[0:3, 0:4])

# Filtering employees above 50000

print("\nEmployees with salary above 50000:")

print(df[df["salary"] > 50000])


print("\n" + "=" * 60)
print("DATA CLEANING")
print("=" * 60)

# Create a copy of original data

df_dirty = df.copy()

# Introduce two missing salary values

df_dirty.loc[0, "salary"] = np.nan
df_dirty.loc[1, "salary"] = np.nan

# Introduce one duplicate row

df_dirty = pd.concat(
    [df_dirty, df_dirty.iloc[[0]]],
    ignore_index=True
)

print("\nDirty Employee Data:")
print(df_dirty)

# Check missing values

print("\nMissing Values:")
print(df_dirty.isnull().sum())

# Check duplicate rows

print("\nDuplicate Rows:")
print(df_dirty.duplicated().sum())



# Remove duplicate rows

df_clean = df_dirty.drop_duplicates().copy()

# Convert salary to numeric

df_clean["salary"] = pd.to_numeric(
    df_clean["salary"],
    errors="coerce"
)

# Calculate median salary

median_salary = df_clean["salary"].median()

print("\nMedian Salary:", median_salary)

# Fill missing salaries with median

df_clean["salary"] = df_clean["salary"].fillna(
    median_salary
)

# Correct data types

df_clean["id"] = df_clean["id"].astype(int)

df_clean["salary"] = df_clean["salary"].astype(int)

# Ensure text columns use string type

for column in ["name", "department", "city"]:
    df_clean[column] = df_clean[column].astype(str)

print("\nCleaned Employee Data:")
print(df_clean)

print("\nMissing Values After Cleaning:")
print(df_clean.isnull().sum())

print("\nDuplicates After Cleaning:")
print(df_clean.duplicated().sum())


print("\n" + "=" * 60)
print("DEPARTMENT DATA")
print("=" * 60)

departments = pd.read_csv(DEPARTMENT_FILE)

print("\nDepartment Data:")
print(departments)



print("\n" + "=" * 60)
print("GROUPBY AND AGGREGATION")
print("=" * 60)

department_summary = df_clean.groupby(
    "department"
).agg(
    headcount=("id", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
).reset_index()

print("\nDepartment Summary:")
print(department_summary)

print("\nHeadcount:")

for _, row in department_summary.iterrows():

    print(
        row["department"],
        int(row["headcount"])
    )


print("\n" + "=" * 60)
print("INNER JOIN")
print("=" * 60)

inner_join = pd.merge(
    df_clean,
    departments,
    on="department",
    how="inner"
)

print(inner_join)


print("\n" + "=" * 60)
print("LEFT JOIN")
print("=" * 60)

left_join = pd.merge(
    df_clean,
    departments,
    on="department",
    how="left"
)

print(left_join)


print("\n" + "=" * 60)
print("OUTER JOIN")
print("=" * 60)

outer_join = pd.merge(
    df_clean,
    departments,
    on="department",
    how="outer",
    indicator=True
)

print(outer_join)

# Find departments without employees

empty_departments = outer_join.loc[
    outer_join["_merge"] == "right_only",
    "department"
].drop_duplicates()

print("\nDepartments with no employees:")
print(empty_departments.tolist())


print("\n" + "=" * 60)
print("CREATING CHARTS")
print("=" * 60)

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

plt.tight_layout()

plt.savefig(
    os.path.join(CHART_DIR, "department_headcount.png")
)

plt.show()
plt.close()

print("Bar chart saved successfully.")

print(
    "Insight: IT has the highest headcount "
    "with 3 employees."
)

plt.figure(figsize=(8, 5))

plt.hist(
    df_clean["salary"],
    bins=5,
    color="orange",
    edgecolor="black",
    label="Employee Salary"
)

plt.title("Employee Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.legend()

plt.tight_layout()

plt.savefig(
    os.path.join(CHART_DIR, "salary_distribution.png")
)

plt.show()
plt.close()

print("Histogram saved successfully.")

print(
    "Insight: The histogram shows employee "
    "salary distribution across different ranges."
)

plt.figure(figsize=(8, 5))

plt.scatter(
    df_clean["id"],
    df_clean["salary"],
    color="green",
    label="Employee Salary"
)

plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()

plt.tight_layout()

plt.savefig(
    os.path.join(CHART_DIR, "salary_scatter.png")
)

plt.show()
plt.close()

print("Scatter plot saved successfully.")

print(
    "Insight: Employee salaries vary across "
    "individual employee records."
)

plt.figure(figsize=(8, 5))

plt.plot(
    department_summary["department"],
    department_summary["average_salary"],
    marker="o",
    color="red",
    label="Average Salary"
)

plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.legend()

plt.tight_layout()

plt.savefig(
    os.path.join(CHART_DIR, "salary_by_department.png")
)

plt.show()
plt.close()

print("Line chart saved successfully.")

print(
    "Insight: The chart compares average salaries "
    "across departments."
)

CLEANED_FILE = os.path.join(
    BASE_DIR, "data", "employees_cleaned.csv"
)

df_clean.to_csv(CLEANED_FILE, index=False)

print("\nCleaned employee data saved successfully.")


print("\n" + "=" * 60)
print("TASK 3 COMPLETED SUCCESSFULLY")
print("=" * 60)

print("Original employee rows:", len(df))

print("Cleaned employee rows:", len(df_clean))

print("Missing salaries introduced: 2")

print("Duplicate rows introduced: 1")

print("Departments analyzed:", len(department_summary))

print("Departments without employees:", empty_departments.tolist())

print("\nGenerated Charts:")

print("1. charts/department_headcount.png")

print("2. charts/salary_distribution.png")

print("3. charts/salary_scatter.png")

print("4. charts/salary_by_department.png")

print("\nAll Task 3 operations completed!")
