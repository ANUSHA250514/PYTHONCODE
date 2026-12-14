def order_total(qty, unit_price, discount=0.0, gst_rate=0.18):

    subtotal = qty * unit_price - discount
    return round(subtotal * (1 + gst_rate), 2)


print(order_total(2, 120))
print(order_total(qty=1, unit_price=1999, discount=200))
print(order_total(1, 1999, gst_rate=0.05))
print(order_total.__doc__.splitlines()[6])





print("--------------")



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
