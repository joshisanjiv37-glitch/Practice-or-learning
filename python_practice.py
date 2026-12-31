word = input("enter a word:")
letter= input("enter a letter")
count = 0
for ch in word:
    if ch == letter:
        count=count+1
        print(count)
        