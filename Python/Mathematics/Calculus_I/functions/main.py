from linear import LinearFunction
from quadratic import QuadraticFunction
from exponential import ExponentialFunction
from funcLog import LogarithmicFunction

a = float(input("Enter coefficient a: "))
b = float(input("Enter coefficient b: "))

function = LinearFunction(a, b)

quantity = int(input("how many x values do you want to enter?: "))

x_values = []

for i in range(quantity):
    x = float(input(f"enter x value {i + 1}: "))
    x_values.append(x)

x, y = function.generate_points(x_values)

print("\n--- Linear Functions Result ---")

#domain
print("X values: ", x)
#image
print("Y values: ", y)

#\ or /
print("Behavior: ", function.behavior())

#axis y and axis x
print("X intercept: ", function.x_intercept())
print("Y intercept: ", function.y_intercept())

#------------------------------------------------
print("\n")
#------------------------------------------------

# Getting quadratic function coefficients
a2 = float(input("Enter coefficient a: "))
b2 = float(input("Enter coefficient b: "))
c = float(input("Enter coefficient c: "))

# Creating the quadratic function
function_02 = QuadraticFunction(a2, b2, c)

# Generating points
x, y = function_02.generate_points(x_values)

print("\n--- Quadratic Function Results ---")

# Domain
print("X values:", x)

# Image
print("Y values:", y)

# Discriminant and roots
print("Discriminant:", function_02.discriminant())
print("Roots:", function_02.roots())

# Concavity
print("Concavity:", function_02.concavity())

# Vertex
print("Vertex:", function_02.vertex())

# Y-axis intercept
print("Y intercept:", function_02.y_intercept())

#------------------------------------------------
print("\n")
#------------------------------------------------

# Getting exponential function base
base = float(input("Enter the base: "))

# Creating the exponential function
function_03 = ExponentialFunction(base)

# Generating points
x, y = function_03.generate_points(x_values)

print("\n--- Exponential Function Results ---")

# Domain
print("X values:", x)

# Image
print("Y values:", y)

# Behavior
print("Behavior:", function_03.behavior())

# Y-axis intercept
print("Y intercept:", function_03.y_intercept())

# Horizontal asymptote
print("Horizontal asymptote:", function_03.horizontal_asymptote())

#------------------------------------------------
print("\n")
#------------------------------------------------

# Creating the logarithmic function
function_04 = LogarithmicFunction(base)

# Generating points
x, y = function_04.generate_points(x_values)

print("\n--- Logarithmic Function Results ---")
print("X values:", x)
print("Y values:", y)
print("Behavior:", function_04.behavior())
print("X intercept:", function_04.x_intercept())
print("Vertical asymptote:", function_04.vertical_asymptote())