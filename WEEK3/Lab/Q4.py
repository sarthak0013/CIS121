age = int(input("Enter Your Age: "))
x = input("Above Or Below Average\nEnter Your Desired Athleticism Goal('Above' or 'Below'): ")
goal = x.lower()

if goal == "above":
    if age <= 79 and age >=60:
        print("45 - 70")
    elif age <= 59 and age >=40:
        print("46 - 71")
    elif age <= 39 and age >=20:
        print("47 - 72")
    else :
        print("Too Old or Too Young.")
elif goal == "below":
    if age <= 79 and age >=60:
        print("71 - 97")
    elif age <= 59 and age >=40:
        print("72 - 94")
    elif age <= 39 and age >=20:
        print("73 - 97")
    else :
        print("Too Old or Too Young.")
else :
    print("Please Input 'Below' or 'Above' only.")


