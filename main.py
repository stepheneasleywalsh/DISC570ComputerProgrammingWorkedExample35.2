import matplotlib.pyplot as p

# First ask for the quadratic to plot
print("I will plot y = ax**3 + bx**2 + cx + d for you")
a = int(input("a: "))
b = int(input("b: "))
c = int(input("c: "))
d = int(input("d: "))
try:
    xStart = int(input("Start at: "))
    xEnd = int(input("End at: "))
except ValueError:
    xStart = -10
    xEnd = 10

# Generate the points
xValues = []
yValues = []
x = xStart
while x <= xEnd:
    xValues.append(x)
    y = a*(x**3) + b*(x**2) + c*x + d
    yValues.append(y)
    x += 0.01
    if round(y,1) == 0:
        print("I found a possible ROOT (solution) at", x)

# Now time to plot
p.plot(xValues,yValues,color="red")
p.title("A Plot Of Your Cubic")
p.grid()
p.xlabel("X")
p.ylabel("Y")
p.axhline()
p.axvline()
p.show()
