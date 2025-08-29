# calculator.py

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    return x / y if y != 0 else "Error: Cannot divide by zero"

def modulus(x, y):
    return x % y if y != 0 else "Error: Cannot mod by zero"

def power(x, y):
    return x ** y

def show_menu():
    print("\n===== Simple Calculator =====")
    print("Select operation:")
    print(" +  : Addition")
    print(" -  : Subtraction")
    print(" *  : Multiplication")
    print(" /  : Division")
    print(" %  : Modulus")
    print(" ** : Exponentiation")
    print(" q  : Quit")
    print("=============================")

def calculator():
    while True:
        show_menu()
        op = input("Enter operation: ").strip()

        if op.lower() == 'q':
            print("👋 Exiting calculator. Goodbye!")
            break

        if op not in ['+', '-', '*', '/', '%', '**']:
            print("❌ Invalid operation.")
            continue

        try:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
        except ValueError:
            print("❌ Invalid input. Please enter numbers.")
            continue

        if op == '+':
            result = add(a, b)
        elif op == '-':
            result = subtract(a, b)
        elif op == '*':
            result = multiply(a, b)
        elif op == '/':
            result = divide(a, b)
        elif op == '%':
            result = modulus(a, b)
        elif op == '**':
            result = power(a, b)

        print(f"✅ Result: {result}")

if __name__ == "__main__":
    calculator()

