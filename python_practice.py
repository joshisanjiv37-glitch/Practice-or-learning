secret =7
guess = int(input("Guess the number: "))
while guess!= secret:
    if guess > secret:
        print("too high")
    else:
        print("too low")
        guess = int(input("guess again:"))
        print("correct")