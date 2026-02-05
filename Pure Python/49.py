def days_in_month(month, year):
    if month<1 or month>12:
        return "Invalid month"
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        leap_year = True
    else:
        leap_year = False
    if month == 2:
        return 29 if leap_year else 28
    elif month in [4, 6, 9, 11]:
        return 30
    else:
        return 31   
print(days_in_month(2, 2020))  