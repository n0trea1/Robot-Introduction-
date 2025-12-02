import random

numbers = [10, 20, 30, 40, 50]

chosen = random.choice(numbers)

guess = int(input("Guess a number: "))

if guess > chosen:
    print("Your guess is too high")
elif guess < chosen:
    print("Your guess is too low")
else:
    print("Correct!")
