#  DATE AND TIME

import time

# Current timestamp
current_time = time.time()
print("Current timestamp:", current_time)

# Time tuple
local_time = time.localtime()
print("Time Tuple:", local_time)


import datetime

# Current date and time
now = datetime.datetime.now()
print("Current Date and Time:", now)


import calendar

# Display calendar of a month
year = 2026
month = 3

print("\nCalendar:")
print(calendar.month(year, month))