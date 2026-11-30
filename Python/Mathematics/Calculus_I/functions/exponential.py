class ExponentialFunction:
    def __init__(self, base):
        if base <= 0:
            raise ValueError("the base must be greater than zero")

        self.base = base

    def calculate(self, x):
        return self.base ** x

    def generate_points(self, x_values):
        y_values = []

        for x in x_values:
            y_values.append(self.calculate(x))

        return x_values, y_values

    def behavior(self):
        if self.base > 1:
            return "increasing"
        elif self.base < 1:
            return "decreasing"
        else:
            return "constant"

    def y_intercept(self):
        return (0, 1)

    def horizontal_asymptote(self):
        if self.base == 1:
            return None

        return 0