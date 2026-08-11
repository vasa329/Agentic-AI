'''
datetime-->date,time module funtionalities
time
import datetime'''
from datetime import datetime
'''a=datetime.now()#returns current time
print(a)
print(type(a))
#based on above datetime object we can abstact seperately as below
d = datetime.now()
da=d.date
m=d.month
y=d.year
print(f'Today is {da}-{m}-{y}')
g=datetime.today()
print(g)
print(type(g))
h=g.weekday()#Monday-0
print(h)
k=g.isoweekday()#ISO-->0-sunday
print(k)
l=g.time
print(l)
#String formatting-->convert datetime to string
print(g.strftime('%w'))#number of days in this month
print(g.strftime("%M"))
print(f'Today is {g.strftime("%A")}')

#we can create a datetime object
b = datetime(2026,8,15)
print(b)
print(type(b))
c = datetime(day=16,month=9,year=2026,hour=10,minute=5)
print(c)
print(type(c))
print(dir(datetime))

#Accept input from user-->convert to datetime object-->return the 
#string format (part day,month name)
a=int(input("enter the date"))
b=int(input("enter the month"))
c=int(input("enter the year"))
print(f'Today is {a}-{b}-{c}')'''
#strtptime()-->String point of time--->datetime-->str format
from datetime import datetime,timedelta
f=datetime.now()
print(f)
print(type(f))
d_obj=datetime.strptime("26-12-1993","%d-%m-%Y")
#print(d_obj)
#print(d_obj.strftime('That day was %A'))
print(f)
print(d_obj)

#days,hours,minutes,seconds
diff = timedelta(days=5,hours=10)
print(diff)

print(f-diff)
print(f+timedelta(hours=5,minutes=30))#this returns current IST
d = f+timedelta(hours=5,minutes=30)
print(d)
print(f'Future date is {d+timedelta(days=5,hours=10)}')

#time-->time functionalities
import time
print(dir(time))
print(time.tzname)
print(time.ctime())#returns in string
print(time.localtime())#returns in structure
d_obj=time.localtime()#reurns in structure
y=d_obj.tm_year
month=d_obj.tm_mday
day=d_obj.tm_mday
print(f"Date is {day}--{month}-{y}")


