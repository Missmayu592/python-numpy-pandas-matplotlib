import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Employee": ["Rahul", "Priya", "Amit", "Sneha"],
    "Performance": [75, 90, 65, 95],
    "Department": ["IT", "HR", "IT", "Finance"]
}


df = pd.DataFrame(data)

plt.bar(df["Employee"], df["Performance"])

plt.title("Employee Performance Report")
plt.xlabel("Employee")
plt.ylabel("Performance Score")

plt.show()


department_avg = df.groupby("Department")["Performance"].mean()

department_avg.plot(kind="bar")

plt.title("Department-wise Performance")
plt.xlabel("Department")
plt.ylabel("Average Performance")

plt.show()