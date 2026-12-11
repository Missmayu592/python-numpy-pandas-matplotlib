import matplotlib.pyplot as plt

students = ["Rahul", "Priya", "Amit", "Sneha", "Tina", "Rekha"]
marks = [55, 90, 78, 83, 10, 50]

plt.bar(students,marks)
plt.title("Student Marks Comparison")
plt.xlabel("Student")
plt.ylabel("Marks")

plt.show()