'''#pass by value
#pass by object reference
#pass by value reference-->Immutable objects(int,float,str,tuple,frozenset)
def update(number):
    """pass by value reference works"""
    number = 15
    number = number*5
    return number
print(update(5))
number=23
print(update(number))
print(number)
print(update('3'))

def update(number):
    """Example Usage"""
    return number*3
    print(update(3))
    print(update(25))
    number=45
    print(update(number))

def update(items):
    """pass  by object Reference"""
    items.append("Mobile")
    return items
cart=['Laptop','Charger']
print(update(cart))
print(cart)


#Functions are turned as First class objects
#A function inside another function --> Enclosing scope(non local)
#A function can be used as an argument to another function->list(map(int,input()))
#A function can call itself (Recursive Functions)
#A function can return another function

#Built-in functions-->python by default has built-in which makes the logic easier
if __name__=="__main__":
   print(2+34)
   print(dir())
   print(dir(__builtins__))

#we will discuss some of widely used built-in functions
print(abs(-23))#returns the absolute value(+ve)
#all(),any()
data=['vasanthi','manju','pradeep']
print(all(data))
data.clear()
print(all(data))
d=[None,23,45]
print(all(d))
print(any(d))
print(bin(6))#return binary representation of an object
print(chr(65))#input any integer-> returns specific character
print(bool(0))#output boolean (True/False)
print(complex())
print(dict(name="vasu",place="codegnan"))
print(divmod(divmod(5,3)))#returns the division modulus in a tuple..
#enumerate(),eval()
details=['codegnan','vasuuu','AAI']
for i in details:
    #print(enumerate(0))
    print(details.index(i),':',i)
    #print(enumerate)
    #print(dict(enumerate(details)))#default counter object is 0
    #print(dict(enumerate(details,1)))
a=eval(input("Enter a dictionary:"))
print(a)
print(id(a))
b=(23,5,6)
print(tuple(sorted(b)))#sorted () by default returns list
print(min(b))
print(max(b))
print(max(['c','code','data']))
print(pow(2,3))
print(tuple(reversed(b)))
print(round(4.56))
print(round(4.567,2))
details=['codegnan','AAAI']
ages=[7,1]
d=dict(zip(details,ages))#zip-->combines multiple collections into one iterable(list,dict)
print(d)

#Recursive Functions,Anonymous Functions
#Recursive Function-->A Function calling itself,Where it makes the smaller problem is broken into multiple times
#Dependce on two cases-->Base case(it indicateswhen to stop the recursion)
#                     -->Recursive case(it makes the problem to be repeated)
syntax:

def function():
    if base_condition:
        return
    function()#we write our recurcive
function()


def test():
    """Without Basecase"""
    return test()
print(test())

#5!--> 5*(5-1)*(5-2)*(5-3)*(5-4)-->120

#Factorial approach using Recursion

def factorial(n):
    "Recursive approach"
    if n == 0 or n == 1:
        return 1
    else:
        return n*factorial(n-1)
n=int(input("Enter a value:"))
print(factorial(n))



def factorial(n):
    "Recursive approach"
    if n == 0 or n ==1:
        return 1
    elif n<0:
        return ("negative value")
    else:
        return n*factorial(n-1)
n=int(input("Enter a value:"))
print(factorial(n))

#Find the sum of natural numbers till 10 using recursive function
def natural(n):
    if n == 1:
        return 1
    else:
        return n+natural(n-1)
print(int(input("Enter a value:")))
print(natural(n))

#Find the sum of natural numbers till 10 using Recursive function
#just in above case change the logic as n+ funname(n-1)

#Task:Build a simple choice chooser
#1-->recursive logic for factorial
#2-->sum of numbers(recursion)
#3-->BMI calculate
#4-->Fibonacci series
#5-->ATM Usecase

#Create a function to return the area of triangle
def rectangle(l,b):
    area=l*b
    return area
print(rectangle(5,4))


#syntax:var_name=lambda parameters:expression
b=lambda l,b : l*b
print(type(b))
print(b(5,6))
 
 #find the area of square using lambda
 c=lambda side:side*side
 side=int(input("Enter the measurements:"))
 printc(side))

 #User Registration in a webpage-->name
 #First Name --> input
 #Last Name --> input
 #Full Name

d=lambda first_name,last_name:first_name+last_name
first_name=input("Enter the first_name")
last_name=input("enter the last_name")
print(d(first_name,last_name))

#To get even number from user input
n=int(input("Enter a value:"))
result=lambda n: "Even" if n%2==0 else "Odd"
print(result(n)) 

#length of sequence
name=input("Enter the message:")
result=lambda name : len(name)
print(result(name))

#filter(),map()

#filter (function,iterable)-->returns the filtered values by satisfying the condition
#yielding the value from iterable

#list of integers
a=list(map(int,input("Enter the values:").split(',')))
print(a)
#Filter only even numbers
b=list(filter(lambda x:x%2==0,a))
print(b)

names=['pavan','Abhiram','nihanth','saikiran','roshan','vasanthi','manimala']
final_names=list(filter(lambda name:len(name)>6,names))
print(final_names)

#map()--> it will apply for every value in an iterable
a=list(map(int,input("Enter the values:").split(',')))
print(a)

names=['codegnan','vasanthi','agentic ai']
result=list(map(lambda name:name.upper(),names))
print(result)

prices =[1000,2500,3500,4000]
final_price = list(map(lambda price: (price-price*0.1),prices))
print(final_price)'''

#reduce()-->this makes cpmplete iterable to be a single value-->functiontools
from functools import reduce
numbers = [1,4,5,7,8]
result = reduce(lambda a,b:a+b,numbers)
print(result)























