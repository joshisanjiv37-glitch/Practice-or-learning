count = 0
last_result = 0

while True:
    print("\n1. addition")
    print("2. subtraction")
    print("3. multiplication")
    print("4. division")
    print("5. square")
    print("6. percentage")
    print("7. exit")

    choice = input("choose option: ")

    if choice == "7":
        print("Total calculations:", count)
        print("Goodbye")
        break

    if choice not in ["1", "2", "3", "4", "5", "6"]:
        print("Invalid option")
        continue

    text = input("Enter a first number (or ans): ")
    if text == "ans":
        num1 = last_result
    else:
        num1 = int(text)

    if choice == "5":
        result = num1 ** 2
    else:
        text = input("Enter a second number (or ans): ")
        if text == "ans":
            num2 = last_result
        else:
            num2 = int(text)

        if choice == "1":
            result = num1 + num2
        elif choice == "2":
            result = num1 - num2
        elif choice == "3":
            result = num1 * num2
        elif num2 == 0:
            print("Cannot divide by zero")
            continue
        elif choice == "4":
            result = num1 / num2
        else:
            result = num1 / num2 * 100

    print("result", result)
    last_result = result
    count += 1