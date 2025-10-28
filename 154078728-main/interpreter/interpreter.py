expression = input("Saisissez une expression arithmétique (ex: 1 + 1) : ")
x, y, z = expression.split(" ")

x = float(x)
z = float(z)

if y == "+":
    result = x + z
elif y == "-":
    result = x - z
elif y == "*":
    result = x * z
elif y == "/":
    result = x / z

print(f"{result:.1f}")
