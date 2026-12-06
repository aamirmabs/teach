import pandas as pd

# Read data from CSV
df = pd.read_csv('students_scores.csv')

# print(df.head())

# print(df.describe())
#
# # Add total and average
df["total"] = df[["assignment_1", "assignment_2", "assignment_3"]].sum(axis=1)

df["average"] = df["total"] / 3
print(df.head())
# print(df.head())
#
# # Highest, lowest, class average
highest = df["average"].max()
lowest = df["average"].min()
class_average = df["average"].mean()
#
# # Who has highest / lowest average?
top_student = df.loc[df["average"].idxmax(), "name"]
bottom_student = df.loc[df["average"].idxmin(), "name"]
#
print("Highest average:", highest, "by", top_student)
print("Lowest average:", lowest, "by", bottom_student)
print("Class average:", class_average)
#
# # print(df)