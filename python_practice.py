num1 = int(input("Enter a first number:"))
num2 = int(input("Enter a second number:"))
print("1. Addition")
print("2. subtraction")
print("3. division")
print("4. multiplely")
choice = input("choose an option")
if choice == "1":
    print("result", num1 + num2)
elif choice == "2":
    print("result", num1 - num2)
elif choice == "3":
    print("result", num1 / num2)
elif choice =="4":
    print("result", num1 * num2)
else:
    print("invalid choice")
    
