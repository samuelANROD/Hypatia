import matplotlib
matplotlib.use("QtAgg")
import matplotlib.pyplot as plt

def plot_linear(x, y):
    plt.plot(x, y)
    plt.title("Linear Function")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.grid(True)

    plt.show()