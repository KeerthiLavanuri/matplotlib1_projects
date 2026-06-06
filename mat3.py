#daily temperature
import matplotlib.pyplot as plt

days = [1,2,3,4,5,6,7]
temp = [30,32,31,35,36,34,33]

plt.plot(days,temp)
plt.title("daily temperature")
plt.xlabel("Days")
plt.ylabel("Temperature(c)")
plt.grid()
plt.show()
