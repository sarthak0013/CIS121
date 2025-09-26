def pooltime(user_grade, user_time):

    time_output = ""

    if user_grade.lower() == "k":
        user_grade = 0

    if user_time.lower() == "morning":
        if 0 <= int(user_grade) <= 3:
            time_output = "9 AM"
        elif 4 <= int(user_grade) <= 8:
            time_output = "10 AM"
        elif 9 <= int(user_grade) <= 12:
            time_output = "11 AM"
        else:
            return "Please enter a valid time."

    elif user_time.lower() == "afternoon":
        if 0 <= int(user_grade) <= 3:
            time_output = "1 PM"
        elif 4 <= int(user_grade) <= 8:
            time_output = "2 PM"
        elif 9 <= int(user_grade) <= 12:
            time_output = "3 PM"
        else:
            return "Please enter a valid time."
            
    else:
        return "Please enter a valid Time.(Morning/Afternoon)"
    
    return time_output


input_grade = input("Enter your Grade: ")
input_time = input("Enter Time(Morning/Afternoon): ")

print(pooltime(input_grade,input_time))