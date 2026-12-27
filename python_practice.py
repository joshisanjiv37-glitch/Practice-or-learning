numbers =[25, 8, 14, 3, 19]
smallest = numbers[0]
for num in numbers:
    if num< smallest:
        smallest = num
        print("smallest:", smallest)