#swap
def swap(a,b):
    a,b=b,a
    return b,a

#converting a string into upper(),lower(),title()
def data(name):
    print (name.lower())
    print (name.upper())
    return (name.title())
#count()
def counts(place):
    place='codegnan'
    print(place)
    print(place.count('d'))
    return(place.count('q'))
#sort()
def sort(details):
    print(details[0:4:2])
    return(details[1:4:2])                                                                                                                                                                
           
#palindrome
def palindrome(name):
    n=name[::-1]
    if n==name:
        return ("palindrome")
    else:
        return("not palindrome")
#Factorial
def fact(n):
    if n>0:
        if n==0 or n==1:
            return 1
        else:
            return n*fact(n-1)
    else:
        return 'invalid number'
#vote
def vote(age):
    if age>=18:
        return("your age is {} years,eligible".format(age))
    else:
        age=18-age
        return(f"after {age} years you can vote")

#GCD
def GCD(a,b):
    while b!=0:
        a,b=b,a%b
    return(a)
#reverse a number
def reverse(n):
    return n[::-1]
'''#BMI usecase
def bmi_calc(*kwargs):
    bmi=(weight)/((height)**2)
    print(bmi)
    if bmi<18.5:
        print(f'you are under weight as BMI is {bmi}')
    elif bmi >18.5 and bmi<24.9:
        print(f'you are normal weight as BMI is {bmi}')
    elif bmi <25 and bmi>29.9:
        print(f'you are over weight need to maintain diet, BMI is {bmi}')
    elif bmi >=30:
        print(f'obisity,your BMI is {bmi}')

for i in range(n):
    if unit=='m':
        pass
    elif unit=='cm':
        height=height/100
    elif unit=='feets':
        height=height*0.3048
bmi_calc()'''
