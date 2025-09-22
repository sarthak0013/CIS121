import math 

human_age = float(input('Enter Your Age: '))
#DOG
dog_year = human_age*7
dog_mth = (dog_year - math.floor(dog_year)) * 12
dog_day = (dog_mth - math.floor(dog_mth)) * 30

#CAT
cat_year = human_age/9
cat_mth = (cat_year - math.floor(cat_year)) * 12
cat_day = (cat_mth - math.floor(cat_mth)) * 30

#HORSE
horse_year = (((human_age**2)-47)/7 + 12)*3
horse_mth = (horse_year - math.floor(horse_year)) * 12
horse_day = (horse_mth - math.floor(horse_mth)) * 30

print(f"DOG:\nYear: {math.floor(dog_year)} Month: {math.floor(dog_mth)} Day: {math.floor(dog_day)}")
print(f"CAT:\nYear: {math.floor(cat_year)} Month: {math.floor(cat_mth)} Day: {math.floor(cat_day)}")
print(f"HORSE:\nYear: {math.floor(horse_year)} Month: {math.floor(horse_mth)} Day: {math.floor(horse_day)}")

