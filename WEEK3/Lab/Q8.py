a = int(input("Enter First Integer: "))
b = int(input("Enter Second Integer: "))
c = int(input("Enter Third Integer: "))

if a > b and a > c :
    print(a)
elif b > a and b > c :
    print(b)
elif c > a and c > b :
    print(c)
else :
    print("Input different Integers.")

   