y = input("Class:\nWarrior\nBard\nWizard\nEnter Your Class: ")
x = input("Enter Your Desired Race('Elf' or 'Ogre'): ")
race = x.lower()
cl = y.lower()

if race == "elf":
    if cl == 'warrior':
        print("150")
    elif cl == 'bard':
        print("75")
    elif cl == 'wizard':
        print("25")
    else:
        print("Input a valid Class.")
elif race == "ogre":
    if cl == 'warrior':
        print("200")
    elif cl == 'bard':
        print("100")
    elif cl == 'wizard':
        print("50")
    else:
        print("Input a valid Class.")
else:
        print("Input a valid Race.")   