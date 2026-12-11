import matplotlib.pyplot as plt


months = ["Jan", "Feb", "Mar", "Apr", "May"]
sales = [10000, 15000, 20000, 25000, 90000]

plt.plot(months, sales)
plt.title("Monthly Sales Report")
plt.xlabel("Months")
plt.ylabel("Sales")

plt.show()