x = ['a',2,False,3.2]

x.append('Test')
x.insert(1,'b')
print(x)
x.remove('a')
x.pop(2)
for item in x:
    if not isinstance(item, (int,float)):
        print(item)

print(x)