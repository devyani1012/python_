import pandas as pd

data = {
    "Name": ["Rahul", "Priya", "Amit"],
    "Maths": [80, 90, 70],
    "Science": [85, 95, 75]
}

df = pd.DataFrame(data)

df["Total"] = df["Maths"] + df["Science"]

print(df)