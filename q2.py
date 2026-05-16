# 2. Age Calculator Program

from datetime import datetime

age = int(input("Enter your age: "))

current_year = datetime.now().year

birth_year = current_year - age

days = age * 365
months = age * 12
weeks = age * 52
hours = days * 24
minutes = hours * 60
seconds = minutes * 60

print("Birth Year:", birth_year)
print("Months:", months)
print("Weeks:", weeks)
print("Days:", days)
print("Hours:", hours)
print("Minutes:", minutes)
print("Seconds:", seconds)