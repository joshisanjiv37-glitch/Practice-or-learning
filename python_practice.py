numbers = [1, 2, 2, 3, 1]
unique = []

for num in numbers:
    if num not in unique:
        unique.append(num)

print(unique)   # [1, 2, 3]