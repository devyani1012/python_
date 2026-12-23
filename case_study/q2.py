
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = sns.load_dataset('car_crashes')

print("Original Dataset:")
print(df.head())


# Q1. Create NumPy array of total crashes (2 Marks)

total_crashes = np.array(df['total'])

print("\nQ1: Total Crashes Array:")
print(total_crashes)


# Q2. Create Series for alcohol-related crashes (5 Marks)

alcohol = pd.Series(df['alcohol'])

print("\nQ2: Alcohol Related Crashes:")
print(alcohol)


# Q3. Check missing values and fill not_distracted with mean (5 Marks)

print("\nQ3: Missing Values:")
print(df.isnull().sum())

mean_value = df['not_distracted'].mean()

df['not_distracted'] = df['not_distracted'].fillna(mean_value)

print("\nMean of not_distracted:")
print(mean_value)

print("\nMissing Values After Filling:")
print(df['not_distracted'].isnull().sum())


# Q4. Select rows where speeding is greater than median (5 Marks)

median_speeding = df['speeding'].median()

result = df[df['speeding'] > median_speeding]

print("\nQ4: Median Speeding:")
print(median_speeding)

print("\nRows where Speeding > Median:")
print(result)


# Q5. Scatter plot of alcohol vs speeding (8 Marks)

plt.figure(figsize=(8, 5))

plt.scatter(
    df['alcohol'],
    df['speeding'],
    color='green',
    marker='o'
)

plt.xlabel('Alcohol')
plt.ylabel('Speeding')

plt.title('Alcohol vs Speeding')

plt.grid(True)

plt.show()
