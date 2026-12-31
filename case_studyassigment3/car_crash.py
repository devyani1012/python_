import numpy as np
import pandas as pd
import matplotlib.pyplot as plt 
df=pd.read_csv("case_studyassigment3/car_crash.csv")
print(df.head())
#Create a NumPy array of total crashes from the dataset. (2 M) 
total_crashes=np.array(df["total"])
print(total_crashes)

#Select all rows where speeding rate is greater than median. (5 M) 
speeding_rate = df["speeding"].median()
print(speeding_rate)

greater_speedind_rate=df[df["speeding"] >speeding_rate]
print(greater_speedind_rate)

median_speeding = df["speeding"].median()

result = df[df["speeding"] > median_speeding]

print(result)
#Create a Series for alcohol-related crashes (alcohol). (5 M) 
alcohol_series = pd.Series(df["alcohol"])

print(alcohol_series)
# Check for missing values and fill missing entries in not_distracted using the column mean. (5 M) 
#print(df["not_distracted"].isnull.mean())
# Check missing values
print(df.isnull().sum())

# Calculate mean
mean_value = df["not_distracted"].mean()

# Fill missing values
df["not_distracted"] = df["not_distracted"].fillna(mean_value)

# Check again
print(df.isnull().sum())
#Plot a scatter plot of alcohol vs speeding. (8 M) 

plt.scatter(
    df["alcohol"],
    df["speeding"],
    color="red"
)
plt.title("alcohol vs speeding.")
plt.xlabel("alchol")
plt.ylabel("speeding")
plt.show()