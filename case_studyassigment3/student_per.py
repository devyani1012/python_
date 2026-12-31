import numpy as np
import pandas as pd
import matplotlib.pyplot as plt 
df=pd.read_csv("case_studyassigment3/student_per.csv")
print(df.head())

#Q1 (a): Extract the Math column as a NumPy array. (2 Marks)
maths_array=np.array(df["Math"])
print(maths_array)

#Calculate the mean of Math marks using NumPy.
maths_mean=np.mean(df["Math"])
print(maths_mean)

#Write Python code to check missing values in all columns of the dataset.
print(df.isnull().sum())

#Fill the missing values in the Math column using its column mean.
#mean=df["Math"].mean()
#df["Math"]=df["Math"].fillna("mean")

mean = df["Math"].mean()

df["Math"] = df["Math"].fillna(mean)

print(df["Math"])

#Calculate the average marks of Math, Science and English using Pandas.
average = df[["Math", "Science", "English"]].mean(axis=0)

print(average)

#Display students whose Math marks are greater than 75
filtered_data=df[df["Math"]>75]
print(filtered_data)

#Find the student with the highest Math marks.
highest_marks=filtered_data["Math"].max()
print(highest_marks)

#Calculate the total marks of each student (Math + Science + English).
df["Total"] = df[["Math", "Science", "English"]].sum(axis=1)

print(df[["Name", "Total"]])
#Rank students according to their total marks.
df["Rank"] = df["Total"].rank(ascending=False)

print(df[["Name", "Total", "Rank"]].sort_values("Rank"))

#Create a bar graph showing the average marks of Math, Science and English.

plt.bar(
    average.index,average.values,color=["blue","purple","pink"]
)

plt.title("average marks  of subject")
plt.xlabel("name of subject")
plt.ylabel("average value")
plt.show()