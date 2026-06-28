try:
    a = int(input("Enter the first number :"))
    b = int(input("Enter the second number :"))

    d = a/b
    print("Division =", d)

except ValueError:
    print("Please enter a number")


