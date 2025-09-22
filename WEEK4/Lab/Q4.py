word = input("Enter a letter (or type done): ")
a = ""

while word != 'done':
    a += word
    word = input("Enter a letter (or type done): ")

print(a)
