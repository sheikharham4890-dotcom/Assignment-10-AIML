try:
    a = float(input("Enter the first number :"))
    b = float(input("Enter the second number :"))

    d = a / b
    print("Division =", d)

except ZeroDivisionError:
    print("Error: Division by zero not allowed")

except ValueError:
    print("Erro: Please enter valid number")

