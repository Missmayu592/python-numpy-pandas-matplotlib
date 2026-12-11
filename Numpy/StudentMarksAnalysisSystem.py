import numpy as np

# print(np.__version__)
students = np.array(["Ali","Sara","Ibrham","Neha","Rahul"])

marks = np.array([
    [59, 89, 99],
    [43, 56, 33],
    [55, 90, 45],
    [45, 67, 100],
    [23, 40, 55]
])

numbers = np.array([10, 20, 30, 40, 50])

print(numbers[1:4])  # [20 30 40]
print(numbers[:3])   # [10 20 30]
print(numbers[::2])  # [10 30 50]

print(marks.ndim)   # 2
print(marks.shape)   #(2, 3)
print(marks.size)    #15 

#Find the Science marks of Rahul using indexing.
print(marks[-1, 1])
# Display the marks of the last three students using slicing.
print(marks[2:])

subjects = np.array(["Maths", "Science", "English"])



print("STUDENT MARKSHEET")
print(marks)

total = np.sum(marks, axis=1)
avarage = np.mean(marks, axis=1)
highest = np.max(marks, axis=1)
lowest = np.min(marks, axis=1)
subject_average = np.mean(marks, axis=0)
result = np.all(marks >= 40, axis=1)

print("\nSTUNDENT PERFORMANCE REPORT")

for i in range(len(students)):
    status = "Pass" if result[i] else "Fail"

    print("\nStudent:", students[i])
    print("Total:", total[i])
    print("Average:", avarage[i])
    print("Highest:",highest[i])
    print("Lowest:",lowest[i])
    print("Result:",status)


print("\nSUBJECT-WISE AVERAGE")

for i in range(len(subjects)):
    print(subjects[i], ":", subject_average[i])

print("\nClass Average:", np.mean(marks))