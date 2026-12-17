
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load Tips dataset
df = sns.load_dataset('tips')

print("Original Dataset:")
print(df.head())

# Q1. Extract total_bill and tip as NumPy arrays (2 Marks)

total_bill = np.array(df['total_bill'])
tip = np.array(df['tip'])

print("\nTotal Bill Array:")
print(total_bill)

print("\nTip Array:")
print(tip)


# Q2. Detect missing values (5 Marks)

print("\nMissing Values:")
print("Total Bill:", df['total_bill'].isnull().sum())
print("Tip:", df['tip'].isnull().sum())


# Q3. Fill missing tip with median (5 Marks)

median_tip = df['tip'].median()

df['tip'] = df['tip'].fillna(median_tip)

print("\nMedian Tip:", median_tip)
print("Missing Tip after filling:", df['tip'].isnull().sum())


# Q4. Rank customers by tip percentage (5 Marks)

df['tip_percentage'] = (df['tip'] / df['total_bill']) * 100

df['rank'] = df['tip_percentage'].rank(
    ascending=False,
    method='dense'
)

df = df.sort_values('tip_percentage', ascending=False)

print("\nCustomer Ranking:")
print(df[['total_bill', 'tip', 'tip_percentage', 'rank']])


# Q5. Scatter plot: Total Bill vs Tip (8 Marks)

plt.figure(figsize=(8, 5))

plt.scatter(df['total_bill'], df['tip'], color='blue')

plt.xlabel('Total Bill')
plt.ylabel('Tip')
plt.title('Total Bill vs Tip')

plt.grid(True)
plt.show()
