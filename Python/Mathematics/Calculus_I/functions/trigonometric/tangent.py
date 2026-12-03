from math import pi ,tan, atan, cos

class TangentFunction:
    def __init__(self, A, B, C, D):
        if B == 0:
            raise ValueError("B cannot be zero")

        self.A = A
        self.B = B
        self.C = C
        self.D = D

    def calculate(self, x):
        angle = self.B * x + self.C

        if cos(angle) == 0:
            raise ValueError("Tangent is undefined for this value.")

        return self.A * tan(angle) + self.D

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
                return "all real numbers are roots"
            return "it has no roots"

        angle = atan(-self.D / self.A)

        x = (angle - self.C + k * pi) / self.B

        return x

    def vertical_asymptote(self, k=0):
        x = (pi / 2 - self.C + k * pi) / self.B

        return x

