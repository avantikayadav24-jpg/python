def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    operation = input("Enter operation (+, -, *, /): ")

    if operation == "+":
        print("Answer:", add(num1, num2))

    elif operation == "-":
        print("Answer:", subtract(num1, num2))

    elif operation == "*":
        print("Answer:", multiply(num1, num2))

    elif operation == "/":
        if num2 == 0:
            print("Error: Cannot divide by zero!")
        else:
            print("Answer:", divide(num1, num2))

    else:
        print("Invalid operation!")

except ValueError:
    print("Error: Please enter valid numbers!")

except ZeroDivisionError:
    print("Error: Cannot divide by zero!")

finally:
    print("Calculator program ended.")