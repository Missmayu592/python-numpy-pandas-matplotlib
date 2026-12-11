import matplotlib.pyplot as plt

categories = ["Food","Rent","Travel","Shooping","Other Expensives"]
expenses = [5000, 15000, 3000, 57000, 10000]

plt.pie(
    expenses,
    labels=categories,
    autopct="%1.1f%%"
)

plt.title("Monthly Expense Distribution")

plt.show()