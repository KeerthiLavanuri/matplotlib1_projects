import matplotlib.pyplot as plt

days = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
hours = [2,3,2.5,4,3,5,6]
max_hours = max(hours)
max_day = days[hours.index(max_hours)]
plt.plot(days, hours, marker='o', label='Study Hours')
plt.scatter(max_day, max_hours, s=100, label='Maximum Study Day')

plt.title("Weekly Study Hours")
plt.xlabel("Days")
plt.ylabel("Hours Studied")
plt.legend()
plt.grid(True)

plt.show()
