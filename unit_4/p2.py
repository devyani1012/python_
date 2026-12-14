import pandas as pd

data = {
    'Name': ['Rahul', 'Priya', 'Amit', 'Sneha'],
    'Age': [20, 21, 19, 22],
    'Marks': [85, 90, 75, 95]
}

df = pd.DataFrame(data)

print(df)
print(df.head())
print(df.tail())
print(df.shape)
print(df.columns)
print(df.index)
print(df.info())
print(df.describe())