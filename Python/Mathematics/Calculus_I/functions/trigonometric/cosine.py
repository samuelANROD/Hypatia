from math import pi, cos, acos

class CosineFunction:
    def __init__(self, A, B, C, D):
        if B == 0:
            raise ValueError("B cannot be zero")

        self.A = A
        self.B = B
        self.C = C
        self.D = D

    def calculate(self, x):
        return self.A * cos(self.B * x + self.C) + self.D

    def generate_points(self, x_values):
        y_values = []

        for x in x_values:
            y_values.append(self.calculate(x))

        return x_values, y_values

    def amplitude(self):
        return abs(self.A)

    def period(self):
        return 2 * pi / abs(self.B)

    def maximum(self):
        return self.D + abs(self.A)

    def minimum(self):
        return self.D - abs(self.A)

    def zeros(self):
        if self.A == 0:
            if self.D == 0:
                return "all real numbers are roots"
            return "it has no roots"

        if -1 <= -self.D / self.A <= 1:
            return (acos(-self.D / self.A) - self.C) / self.B

        return "it has no roots"
