#import seaborn as sns

#tips = sns.load_dataset('tips')

#tips.to_csv('iris.csv', index=False)

#print(tips.head())

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt 
df = pd.read_csv("Iris.csv")

print(df.head())

total_bill = np.array(df['total_bill'])
tip = np.array(df['tip'])

print("Total Bill Array:")
print(total_bill)

print("Tip Array:")
print(tip)

print("Missing values in total_bill:")
print(df['total_bill'].isnull().sum())

print("Missing values in tip:")
print(df['tip'].isnull().sum())

median_tip = df['tip'].median()

df['tip'] = df['tip'].fillna(median_tip)

print("Median Tip:", median_tip)

print("After filling missing values:")
print(df['tip'].isnull().sum())

# Calculate tip percentage
df['tip_percentage'] = (df['tip'] / df['total_bill']) * 100

# Rank customers by tip percentage
df['rank'] = df['tip_percentage'].rank(
    ascending=False,
    method='min'
)

# Display results
print(df[['total_bill', 'tip', 'tip_percentage', 'rank']])
# Q5. Scatter plot: Total Bill vs Tip

plt.scatter(
    df['total_bill'],
    df['tip'],
    color='blue',
    marker='o'
)

plt.title("Total Bill vs Tip")
plt.xlabel("Total Bill")
plt.ylabel("Tip Amount")

plt.show()