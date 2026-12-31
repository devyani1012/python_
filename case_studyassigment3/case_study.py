import numpy as np
import pandas as pd
import matplotlib.pyplot as plt 
#import matplotlib.pyplot as plt
df=pd.read_csv("case_studyassigment3/tips.csv")
#print(df.head())
#1. Display the first 10 records and dataset information. (3 Marks)
#print(df.head(10))
#Find the average, maximum and minimum tip. (5 Marks)
print("average tips :",df["tip"].mean())
print("maxmium tip:",df["tip"].max())
print("minimum tip:",df["tip"].min())
#3. Display customers whose total bill is greater than 20. (5 Marks)
#result = df[df["total_bill"]>20]
#print(result)
#4. Group customers by day and calculate the average total bill for each day. (5 Marks)
result = df.groupby("day")["total_bill"].mean()

print(result)
#5. Draw a bar chart showing the average total bill for each day. (7 Marks)
result = df.groupby("day")["total_bill"].mean()

#plt.bar(result.index, result.values)

#plt.title("Average Total Bill by Day")
#plt.xlabel("Day")
#plt.ylabel("Average Total Bill")

#plt.show()
#extract total bill and tip as numpy array
total_bill_array=np.array(df["total_bill"])
print(total_bill_array)
tip_array=np.array(df["tip"])
print(tip_array)