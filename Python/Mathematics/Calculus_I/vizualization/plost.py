import matplotlib
matplotlib.use("QtAgg")
import matplotlib.pyplot as plt

def plot_linear_intercepts(x, y, x_intercept, y_intercept):
    fig, (ax1, ax2) = plt.subplots(1, 2)
    ax1.plot(x, y)
    ax1.set_title("Linear Function")
    ax1.set_xlabel("x")
    ax1.set_ylabel("f(x)")
    ax1.grid(True)

    ax2.plot(
        [x_intercept[0], y_intercept[0]],
        [x_intercept[1], y_intercept[1]]
    )
    ax2.scatter(*x_intercept)
    ax2.scatter(*y_intercept)
    ax2.set_title("P(0 ; y) and P(x ; 0)")
    ax2.set_xlabel("x")
    ax2.set_ylabel("f(x)")
    ax2.grid(True)

    plt.show()