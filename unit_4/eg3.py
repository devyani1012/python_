#healthcare analysis

import numpy as np
#columns :patient 1,2, ad 3
#rows:illustratve timing of heart rate

heart_rate=np.array([
    [72,80,85],
    [89,97,98],
    [90,89,88]
])
print(heart_rate)
#average heart of each patient
print(heart_rate.mean(axis=0))

#highest heart rate of each person
print(heart_rate.max(axis=0))

#reading above 80
print(heart_rate>90)