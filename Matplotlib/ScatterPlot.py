import matplotlib.pyplot as plt

hours = [1,2,3,4,5,6,7]
marks = [35,40,50,55,65,43,90]

plt.scatter(hours, marks)
plt.title("Study Hours VS Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")

plt.show()