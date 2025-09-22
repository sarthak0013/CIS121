larger = int(input("Enter a bigger Integer: "))
smaller = int(input("Enter a smaller Integer: "))

count = 0

while larger/2 > smaller:
    larger/=2
    count += 1

print(count)