from math import sqrt

class QuadraticFunction:
    # Initialize the quadratic function coefficients
    def __init__(self, a, b, c):
        if a == 0:
            raise ValueError("the coefficient 'a' cannot be zero")

        self.a = a
        self.b = b
        self.c = c

    # Calculate the function output for a given x value
    def calculate(self, x):
        return self.a * x **2 + self.b * x + self.c

    # Calculate the discriminant to determine the number of real roots
    def discriminant(self):
        return self.b ** 2 - 4 * self.a * self.c

    # Calculate the real roots using the quadratic formula
    def roots(self):
        delta = self.discriminant()

        if delta < 0:
            return None
        elif delta == 0:
            x = -self.b / (2 * self.a)
            return (x,)
        else:
            x1 = (-self.b + sqrt(delta)) / (2 * self.a)
            x2 = (-self.b - sqrt(delta)) / (2 * self.a)

            return x1, x2

    # Generate corresponding x and y values for plotting
    def generate_points(self, x_values):
        y_values =[]

        for x in x_values:
            y_values.append(self.calculate(x))

        return x_values, y_values

    # Determine the concavity of the parabola
    def concavity(self):
        if self.a > 0:
            return "concave up"
        else:
            return "concave down"

    # Calculate the vertex coordinates and identify the minimum or maximum point
    def vertex(self):
        delta = self.discriminant()

        xv = -self.b / (2 * self.a)
        yv = -delta / (4 * self.a)

        if self.a > 0:
            return "minimum point", (xv, yv)
        else:
            return "maximum point", (xv, yv)