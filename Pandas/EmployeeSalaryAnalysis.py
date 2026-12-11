import pandas as pd


data = {
    "Employee": ["Rahul","Priti","Harshal","Neha"],
    "Department":["IT","HR","IT","Finance"],
    "Salary":[600000,5000,750000,70000]
}


df = pd.DataFrame(data)
print(df)
# Find employees earning more than ₹50,000.
print(df[df["Salary"]> 500000])
print(df["Salary"].mean())
# Find the highest-paid employee.
print(df["Salary"].max())
# Group employees by department.
print(df.groupby("Department")["Employee"].apply(list))
print(df.isnull())
