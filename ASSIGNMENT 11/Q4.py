try:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    d = a / b
    print("Division =", d)

except ValueError:
    print("Error: Please enter valid numbers.")

except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

else:
    print("Division performed successfully!")