a = float(input("First number: "))
b = float(input("Second number: "))
sign = input("Enter +, -, * or /: ")

if sign == "+":
    print(a + b)
elif sign == "-":
    print(a - b)
elif sign == "*":
    print(a * b)
elif sign == "/":
    if b != 0:
        print(a / b)
    else:
        print("Cannot divide by zero")
else:
    print("Invalid sign")