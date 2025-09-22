n1 = int(input('Pick First Number: '))
n2 = int(input('Pick Second Number: '))
a = int(input('Type 1 for addition.\nType 2 for substraction.\nType 3 for multiplication.\nType 4 for division.'))

if (a == 1):
    print(f'{n1} + {n2} = {n1 + n2}')
elif (a == 2):
    print(f'{n1} - {n2} = {n1 - n2}')
else:
    print('Wrong Input.')