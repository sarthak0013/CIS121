def is_fever(user_temp):
    output = ""

    if user_temp[-1].lower() == "f":
        if float(user_temp[:-1]) > 98.6:
            output = "Is A Fever."
        else:
            output = "Is Not A Fever."
    
    elif user_temp[-1].lower() == "c":
        if float(user_temp[:-1]) > 37.0:
            output = "Is A Fever."
        else:
            output = "Is Not A Fever."
    
    return output

input_temp = input("Enter Your Temp: ")
print(is_fever(input_temp))