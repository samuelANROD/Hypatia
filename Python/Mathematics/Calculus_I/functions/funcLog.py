from math import log

class LogarithmicFunction:
    def __init__(self, base):
        if base <= 0 or base ==0:
            raise ValueError("the base must be positive and different from one")

        self.base = base

    def calculate(self, x):
        if x <= 0:
            raise ValueError("the logarithm argument must be greater than zero")

        return log(x, self.base)

    def generate_points(self, x_values):
        y_values = []

        for x in x_values:
            y_values.append(self.calculate(x))

        return x_values, y_values

    def behavior(self):
        if self.base > 1:
            return "increasing"
        else:
            return "decreasing"

    def x_intercept(self):
        return (1, 0)

    def vertical_asymptote(self):
        return 0
