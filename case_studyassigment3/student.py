import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
#a. Read the CSV file using Pandas.

#b. Display the first 5 records and dataset information.

df=pd.read_csv("case_studyassigment3/student.csv",sep="\t")
print(df.head())

#a. Convert the Math column into a NumPy array.
math_array=np.array(df["Math"])
print(math_array)

#b. Calculate mean, median and standard deviation of Math marks.
mean=np.mean(df["Math"])
median=np.median(df["Math"])
std=np.std(df["Math"])
print("mean of math:",mean)
print(median)
print(std)

#a. Display students whose Math marks are greater than 75.
filtered_data=df[df["Math"]>75]
print(filtered_data)

#b. Calculate the average marks of each subject.
average = df[["Math", "Science", "English"]].mean(axis=0)

print("Average marks of each subject:")
print(average)

#a. Create a bar graph showing the average marks of each subject.
plt.bar(average.index,average.values,color=["yellow","black","pink","red"])
plt.title("average markd of es=ach subject")
plt.ylabel("average value")
plt.xlabel("name od subject")
plt.show()
