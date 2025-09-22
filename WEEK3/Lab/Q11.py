from random import randint
value = randint(0,1)
guess = input("Enter Heads/Tails: ").lower()

if value == 0:
    if guess == 'heads':
        print("Correct The Result Was Heads!")
    elif guess == "tails" :
        print("InCorrect The Result Was Heads!")
elif value == 1:
    if guess == 'heads':
        print("InCorrect The Result Was Tails!")
    elif guess == "tails" :
        print("Correct The Result Was Tails!")