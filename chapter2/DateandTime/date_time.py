import datetime

x=datetime.datetime.now()
print("current date and time:",x)
print("date:",x.strftime("%d-%m-%y"))

x=datetime.date.today()
print("year:",x.year)
print("day:",x.day)
print("month:",x.month)

x=datetime.timedelta()
print("time:",x)

