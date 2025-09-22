num = int(input("Pick a highway number: "))
if num > 0 and num <= 99:
    if num == 0:
        print("invalid")
    elif num % 2 != 0:
        print(f"I-{num} runs north/south")
    elif num % 2 == 0:
        print (f"I-{num} runs east/west")

elif num > 99 and num <= 999:
    num_string = str(num)
    new_num = int(num_string[-1])
    if new_num % 10 == 0:
        print ("Invalid")
    elif new_num % 2 != 0:
        print (f"I-{num} runs north/south")
    elif new_num % 2 == 0:
        print (f"I-{num} runs east/west")