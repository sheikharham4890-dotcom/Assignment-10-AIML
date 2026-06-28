try:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    d = a / b
    print("Division :", d)

    text = input("Enter a number as a string: ")
    number = int(text)
    print("Converted Integer:", number)

except ZeroDivisionError:
    print("Error: Division by zero  not allowed.")

except ValueError:
    print("Error: Invalid input. Please enter vallid values only.")