a = input("Enter Red, Yellow or Green: ")
light_color = a.lower()
if light_color == 'red' :
    print("Stop")
elif light_color == 'yellow' :
    print("Yield")
elif light_color == 'green' :
    print("Go")
else :
    print("Please Input a valid Input")
