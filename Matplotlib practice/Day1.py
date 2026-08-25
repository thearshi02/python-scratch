import matplotlib.pyplot as plt
x=[1,2,3,4,5]
y=[2,3,4,5,6]
plt.plot(x,y)
plt.title("Temperature over days")
plt.xlabel("Days")
plt.ylabel("Temperature")
plt.grid()
plt.legend()
plt.show()