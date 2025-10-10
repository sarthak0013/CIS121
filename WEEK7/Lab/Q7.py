def min_grade(lowest_grade):
    lowest = ""

    for key in lowest_grade:
        if lowest_grade[key] == min(lowest_grade.values()):
            lowest += key

    return lowest

low = {"Physics":82, "Math":65, "History":75, "Biology":95, "English":87}
print(min_grade(low))

