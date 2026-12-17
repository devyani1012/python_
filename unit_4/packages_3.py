
import matplotlib.pyplot as plt

# Student names
students = ['Amit', 'Rahul', 'Priya', 'Sneha', 'Neha']

# Student marks
marks = [85, 70, 90, 65, 80]

# Create bar chart
plt.bar(students, marks, color='blue')

# Add labels and title
plt.xlabel('Student Names')
plt.ylabel('Marks')
plt.title('Student Marks Analysis')

# Display chart
plt.show()
