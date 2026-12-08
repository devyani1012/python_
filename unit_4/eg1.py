import numpy as np
students = np.array(["sneha","devyani","shruti","kasturi","dev"])
print(students)
#creating arr to stored marks
marks =np.array([
    [15,20,35,40,50],
    [30,20,35,40,50],
    [50,20,35,40,50],
    [60,90,70,80,50],
    [25,20,35,40,50],
                 
])
#find average of all student
student_avg = marks.mean(axis=1)
print(student_avg)


#no of student failed
failed=(marks<40).sum(axis=1)
print(failed)


#student who average is lower than 40
sup=students[student_avg<40]
print(sup)


#student with highest marks
highest=marks.max(axis=0)
print(highest)


#student with lowest marks
lowest=marks.min(axis=0)
print(lowest)


# totalmarks of student
total = marks.sum(axis=1)
print(total)
for i in range(len(students)):
    print(students[i],total[i])

#calculate student scores above 75 average
avg_student=marks.mean(axis=1)
print(avg_student)
top_student=students[avg_student<75]
print(top_student)