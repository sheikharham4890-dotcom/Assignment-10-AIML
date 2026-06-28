
try:
    a = int(input("Enter a number: "))
    d = 100 / a
    print("Division:", d)

except (ValueError, ZeroDivisionError):
    print("Error: Invalid number or division by zero not allowed.")