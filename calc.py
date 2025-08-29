# Simple Calculator in Python

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error! Division by zero."
    return a / b

print("Simple Calculator")
print("Operations: add, subtract, multiply, divide")

op = input("Enter operation: ").strip().lower()
x = float(input("Enter first number: "))
y = float(input("Enter second number: "))

if op == "add":
    print("Result:", add(x, y))
elif op == "subtract":
    print("Result:", subtract(x, y))
elif op == "multiply":
    print("Result:", multiply(x, y))
elif op == "divide":
    print("Result:", divide(x, y))
else:
    print("Invalid operation")

