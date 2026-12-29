a, b = map(int, input("Enter two numbers: ").split())
x, y = a, b

while y:
    x, y = y, x % y

print("GCD:", x)
print("LCM:", a * b // x)