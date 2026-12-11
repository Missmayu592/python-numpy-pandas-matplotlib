import matplotlib.pyplot as plt

marks = [35, 45, 50, 55, 60, 65, 75, 80, 85, 90, 95]

plt.hist(marks, bins=5)
plt.title("Marks Distribution")
plt.xlabel("Marks Range")
plt.ylabel("Number of Students")

plt.show()