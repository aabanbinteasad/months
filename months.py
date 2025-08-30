import calendar

print("Months of the year:\n")

for month in calendar.month_name:
    if month: 
        print(month)
print("\nTotal number of months in a year:", len(calendar.month_name) - 1)