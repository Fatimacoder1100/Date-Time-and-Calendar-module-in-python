#Current Date and Time
from datetime import date, time, datetime

today = date.today()
now = datetime.now()

print("Today's date : ", today)
print("\n Current date and time : ", now)

print("\n Date components : ", today.year, today.month, today.day)