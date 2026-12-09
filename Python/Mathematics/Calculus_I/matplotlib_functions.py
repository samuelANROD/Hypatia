import matplotlib
matplotlib.use("QtAgg")
import matplotlib.pyplot as plt
import numpy as np

x = np.array([1])
y = np.array([1])

plt.scatter(x, y)
plt.show()