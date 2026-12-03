from math import pi, sin, cos, atan

class CotangentFunction:
    def __init__(self, A, B, C, D):
        if B == 0:
            raise ValueError("B cannot be zero")

        self.A = A
        self.B = B
        self.C = C
        self.D = D

    def calculate(self, x):
        angle = self.B * x + self.C

        if abs(sin(angle)) < 1e-10:
            raise ValueError("cotangent is undefined for this value.")

        return (self.A * (cos(angle) / sin(angle))) + self.D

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
        return pi / abs(self.B)

    def zeros(self, k=0):
        if self.A == 0:
            if self.D == 0:
                return "all points in the domain are roots"
            return "it has no roots"

        if self.D == 0:
            angle = pi / 2
        else:
            angle = atan(-self.A / self.D)

        x = (angle - self.C + k * pi) / self.B

        return x

    def vertical_asymptote(self, k=0):
        return (k * pi - self.C) / self.B
