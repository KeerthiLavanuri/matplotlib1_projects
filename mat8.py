import matplotlib.pyplot as plt
players = ["Virat","Rohit","Gill","Rahul","Hardik"]
runs = [75,45,90,60,35]
plt.subplot(1,2,1)
plt.bar(players, runs)
plt.title("Runs")
plt.subplot(1,2,2)
plt.pie(runs, labels=players, autopct='%1.1f%%')
plt.title("Contribution %")
plt.tight_layout()
plt.show()
