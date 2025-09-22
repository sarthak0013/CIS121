a = int(input("Enter First Integer: "))
b = int(input("Enter Second Integer: "))
c = int(input("Enter Third Integer: "))

if a == b:
    if b == c:
        print("You Entered the same number three times.")
    else:
        print("You Entered the same number two times.")
elif b == c:
    print("You Entered the same number two times.")
elif a == c:
    print("You Entered the same number two times.")
else:
    print("None are same.")