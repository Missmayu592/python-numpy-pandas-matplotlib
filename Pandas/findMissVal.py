import pandas as pd

data = {
    "Name": ["Rahul", "Priya", "Amit"],
    "Marks": [85, None, 78]
}

df = pd.DataFrame(data)

print(df.isnull())

df["Marks"] = df["Marks"].fillna(
    df["Marks"].mean()
)

print(df)