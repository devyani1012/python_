import pandas as pd

marks = pd.Series([80, 75, 90, 65, 88])

print(marks)
print("First mark:", marks[0])
print("Maximum:", marks.max())
print("Minimum:", marks.min())
print("Average:", marks.mean())