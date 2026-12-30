# for i in range(1, 6):
#     print("*" * i)

number=input("Enter a number:")
total = 0
for digit in number:
    total =total + int(digit)
    print("sum", digit)
    