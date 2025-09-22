n = int(input("Enter a integer: "))

while n != 1:
    if n % 2 == 0:
        n /= 2
    elif n % 2 == 1:
        n = 3*n + 1

print(n)
