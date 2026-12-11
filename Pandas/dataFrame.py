import pandas as pd

data = {
    "Name": ["Rahul", "Priya", "Amit"],
    "Age": [22,43,29],
    "Marks": [85, 50, 78]
}

df = pd.DataFrame(data)
print(df)
print(df["Name"])
print(df[["Name","Marks"]])

top_students = df[df["Marks"]>80]
print(top_students)

print(df["Marks"].sum())
print(df["Marks"].min())
print(df["Marks"].max())
print(df["Marks"].mean())
print(df["Marks"].count())

# Sort students by marks in descending order

sorted_data = df.sort_values(
    by="Marks",
    ascending=False
)

print(sorted_data)