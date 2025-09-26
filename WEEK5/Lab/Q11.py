def convert_knuts(knuts):
    output = ""
    sickle = knuts // 29
    rem_knuts = knuts % 29

    galleon = sickle // 17
    rem_sickle = sickle % 17

    if galleon > 0:
        output =  f"{galleon} galleon. "
    if rem_sickle >0:
        output = output + f"{rem_sickle} sickle. "
    if rem_knuts >0:
        output = output + f"{rem_knuts} knuts."

    return output

user_input = int(input('Enter Total Knuts: '))
print(convert_knuts(user_input))