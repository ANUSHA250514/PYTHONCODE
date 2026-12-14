def calculate(num1, num2, operation):

    if operation == "+":
        return num1 + num2

    elif operation == "-":
        return num1 - num2

    elif operation == "*":
        return num1 * num2

    elif operation == "/":
        return num1 / num2

    else:
        return "Invalid operation"


# Get input from user
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
op = input("Enter operation (+, -, *, /): ")

# Function call
result = calculate(a, b, op)

print("Result:", result)
