#monthly expences

import matplotlib.pyplot as plt

categories = ["Food", "Transport", "Rent", "Shopping"]
expenses = [5000, 2000, 8000, 3000]

plt.pie(expenses, labels=categories, autopct='%1.1f%%')
plt.title("Monthly Expenses")
plt.show()
