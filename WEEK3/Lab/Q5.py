a = int(input("Enter First Integer: "))
b = int(input("Enter Second Integer: "))
c = int(input("Enter Third Integer: "))

if a < b and a < c :
    if b < c:
        print(f"{a},{b},{c}")
    elif c < b:
        print(f"{a},{c},{b}")
elif b < a and b < c :
    if a < c:
        print(f"{b},{a},{c}")
    elif c < a:
        print(f"{b},{c},{a}")
elif c < a and c < b :
    if a < b:
        print(f"{c},{a},{b}")
    elif b < a:
        print(f"{c},{b},{a}")
else :
    print("Input different Integers.")

   