def f(num):
    sum = ((num + 2)*4)
    return (sum + 2)*4

num = int(input("Enter a number: "))

def f2(num):
    return num + 10


for num in range(0,100):
    print(f"Add 2 multiply by 4: {f(num)}")
    print(f"Add 10: {f2(num)}")