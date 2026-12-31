import numpy as np
import pandas as pd 
import matplotlib.pyplot as plt

df=pd.read_csv("case_studyassigment3/iris.csv")
#print(df.head())

#1.	Convert the sepal_length column of the Iris dataset into a NumPy array.
#  Display the first five elements and the shape of the resulting array (2M)
sepal_length_array=np.array(df["sepal_length"])
print(sepal_length_array)

#a. Filter all records where petal_length is greater than 4.5.
filtered_data= df[df["petal_length"] > 4.5]

print(filtered_data)

#c. Count the number of flowers belonging to each species in the filtered dataset.
count=filtered_data["species"].value_counts()
print(count)

#3.	Calculate the following statistical measures for all four numerical columns using NumPy: (5 M)
#a. Mean
mean=np.mean(df[["sepal_length","sepal_width","petal_length","petal_width"]],axis=0)
print("mean of all column")
print(mean)

#b. Median
median=np.median(df[["sepal_length","sepal_width","petal_length","petal_width"]],axis=0)
print("median of all column")
print(median)

#c. Standard deviation
std=np.std(df[["sepal_length","sepal_width","petal_length","petal_width"]],axis=0)
print("std of all column")
print(std)

#Store the calculated results in a Pandas DataFrame and display the statistical summary.
#  Perform species-wise analysis using Pandas.(5 M)

result = pd.DataFrame({
    "Mean": mean,
    "Median": median,
    "Standard Deviation": std
}, index=["sepal_length", "sepal_width", "petal_length", "petal_width"])

print(result)

#a. Group the dataset based on the species column.
sepecies_group=df.groupby("species")
print(sepecies_group)
#b. Calculate the average sepal length, sepal width, petal length and petal width for  each species.
average=sepecies_group.mean()
print(average)
#c. Identify the species having the highest average petal length.
highest_average=average["petal_length"].idxmax()
print(highest_average)

#4.	Create a bar graph to compare the average petal length of 
# the three species of Iris flowers. (8M)

average_petal=df.groupby("species")["petal_length"].mean()
print(average_petal)
#

plt.bar(
    average_petal.index,average_petal.values,color=["blue","red","green"]
)
plt.title("average petal length")
plt.xlabel("types of apecies")
plt.ylabel("no of  avg patel")
plt.show()