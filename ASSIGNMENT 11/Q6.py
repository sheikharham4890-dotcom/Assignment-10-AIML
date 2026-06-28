try:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    d = a / b
    print("Division =", d)

except ValueError:
    print("Error: Please enter valid number.")

except ZeroDivisionError:
    print("Error: Division by zero not allowed.")

else:
    print("Success")

finally:
    print("Thanks")