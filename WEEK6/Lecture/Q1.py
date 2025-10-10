
word = "Peter Piper picked a peck of pickled peppers"
# result = ['Peter', 'Piper', 'picked', 'a', 'peck', 'of', 'pickled', 'peppers']
# print(word.split() == result)
# print(word.split())
result = []
for i in word.split():
    result = i
    print(result ,end = " ")