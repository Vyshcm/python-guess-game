import random

print("🎲 Welcome to the Number Guessing Game!")
number_to_guess = random.randint(1, 10)

while True:
    try:
        guess = int(input("Guess a number between 1 and 10: "))
        if guess < 1 or guess > 10:
            print("Please choose a number between 1 and 10.")
            continue
        if guess == number_to_guess:
            print("🎉 Congratulations! You guessed it right.")
            break
        else:
            print("❌ Wrong guess. Try again!")
    except ValueError:
        print("Please enter a valid number.")
