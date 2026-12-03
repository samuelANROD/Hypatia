from math import cos, pi, acos

class SecantFunction:
    def __init__(self, A, B, C, D):
        if B == 0:
            raise ValueError("B cannot be zero")

        self.A = A
        self.B = B
        self.C = C
        self.D = D

    def calculate(self, x):
        angle = self.B * x + self.C

        if abs(cos(angle)) < 1e-10:
            raise ValueError("secant is undefined for this value.")

        return (self.A * (1 / cos(angle))) + self.D

    def generate_points(self, x_values):
        valid_x = []
        y_values = []

        for x in x_values:
            try:
                y = self.calculate(x)
                valid_x.append(x)
                y_values.append(y)

            except ValueError:
                continue

        return valid_x, y_values

    def period(self):
        return 2 * pi / abs(self.B)

    def vertical_asymptote(self, k=0):
        return (pi / 2 - self.C + k * pi) / self.B

    def zeros(self, k=0):
        if self.A == 0:
            if self.D == 0:
                return "all real numbers are roots"
            return "it has no roots"

        if self.D == 0 or abs(self.A / self.D) > 1:
            return "it has no roots"

        angle = acos(-self.A / self.D)

        x1 = (angle - self.C + 2 * k * pi) / self.B
        x2 = (-angle - self.C + 2 * k * pi) / self.B

        return x1, x2

    def range(self):
        if self.A == 0:
            return (self.D, self.D)

        lower_limit = self.D - abs(self.A)
        upper_limit = self.D + abs(self.A)

        return (float("-inf"), lower_limit), (upper_limit, float("inf"))