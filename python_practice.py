num = int(input("Enter a number:"))
is_prime = num > 1
for i in range(2, num):
    if num% i == 0:
        is_prime = False
        break
    if is_prime:
        print("prime")
    else:
        print("not prime")
        