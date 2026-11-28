class LinearFunction:
    # Initialize the function coefficients
    def __init__(self, a, b):
        if a == 0:
            raise ValueError("the coefficient 'a' cannot be zero")

        self.a = a
        self.b = b

    # Calculate the function output for a given x value
    def calculate(self, x):
        return self.a * x + self.b

    # Generate corresponding x and y values for plotting
    def generate_points(self, x_values):
        y_values = []

        for x in x_values:
            y_values.append(self.calculate(x))

        return x_values, y_values

    # Determine whether the function is increasing or decreasing
    def behavior(self):
        if self.a > 0:
            return "increasing"
        else:
            return "decreasing"

    # Calculate the intersection point with the x-axis
    def x_intercept(self):
        return (-self.b / self.a, 0)

    # Calculate the intersection point with the y-axis
    def y_intercept(self):
        return (0, self.b)
