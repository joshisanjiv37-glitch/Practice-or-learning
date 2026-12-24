# GAME
import random

secret_number = random.randint(1, 100)
attempt = 0

print("=== Number Guessing Game ===")
print("Guess a number between 1 and 100")

while True:
    guess = int(input("Enter your guess: "))
    attempt += 1

    if guess > secret_number:
        print("Too high, try again")
    elif guess < secret_number:
        print("Too low, try again")
    else:
        print("Congratulations! You guessed correctly")
        print("Secret number:", secret_number)
        print("Total attempts:", attempt)
        break