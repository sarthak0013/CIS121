with open("WEEK14/LibraryVisits.csv", "r") as daily_visits:
    for row in daily_visits:
        row_items = row.split(",")
        print(row_items)