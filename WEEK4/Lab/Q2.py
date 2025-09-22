word = input("Enter a word: ")
a = ""

for i in range(1, len(word), 2):
    a += word[i]

print(a)