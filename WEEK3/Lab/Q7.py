knuts = int(input("Enter Total Knuts: "))
sickle = knuts // 29
rem_knuts = knuts % 29

galleon = sickle // 17
rem_sickle = sickle % 17

if galleon > 0:
    print(f"{galleon} galleon.")
if rem_sickle >0:
    print(f"{rem_sickle} sickle.")
if rem_knuts >0:
    print(f"{rem_knuts} knuts.")
