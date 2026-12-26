# num = int(input("Enter a number:"))
# for i in range (1, 11):
#     # print(num, "x", i, "=", num*i)

# COUNT VOWELS
word = input("Enter a word:")
count = 0
for letter in word.lower():
    if letter in "aeiou":
        coun = count + 1
        print("vowels", count)
        