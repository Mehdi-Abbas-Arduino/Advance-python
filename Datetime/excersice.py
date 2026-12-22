from datetime import datetime

day = datetime.now()

x = day.strftime("%d/%m/%Y, %H:%M:%S")

print(x)


time = "5 December, 2019"

day = datetime.strptime(time,"%d %B, %Y")

print(day)

from datetime import timedelta

# t1 = datetime(year = 2019, month = 1, day = 0, hour = 0, minute = 0, second = 0)
# # t2 = datetime(year = 2026, month = 1, day = 0, hour = 0, minute = 0, second = 0)
# diff = t2 - t1
# print('Time left for new year:', diff)


time2 = '1 January 1970'

day = datetime.strptime(time2,"%d %B %Y")

print(day)


t1 = datetime(day=day.day,month=day.month,year=day.year)
t2 = datetime.now()

print(f"Difference is {t2-t1}")

# Trading Platforms: The datetime module can help record transaction timestamps, track price updates, and measure time differences between buying and selling activities. Accurate timekeeping is essential because delays or outdated information can affect trading decisions and financial outcomes.