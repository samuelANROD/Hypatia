class LinearFunction:
    def __init__(self, a, b):
        if a == 0:
            raise ValueError("the coefficient 'a' cannot be zero")

        self.a = a
        self.b = b

    def calculate(self, x):
        return self.a * x + self.b

    def generate_points(self, x_values):
        y_values = []

        for x in x_values:
            y_values.append(self.calculate(x))

        return x_values, y_values

    def behavior(self):
        if self.a > 0:
            return "increasing"
        else:
            return "decreasing"

    def x_intercept(self):
        return (-self.b / self.a, 0)

    def y_intercept(self):
        return (0, self.b)
