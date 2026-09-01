'''
list comprehensions-->In python its a precise/easiest way to create lists

syntax:[expression for item in iterable]
iterable-->list,tuple,set,dict or range()
#we need to append elements into list
list=[]
for i in range(10):
    list.append(i)
    print(list)

#the same above using list comprehension
list=[i for i in range(10)]
print(list)

#Get the squares of numbers
data=[i**2 for i in range(10)]
print(data)

#converting strings to uppercase/lowercase
details=['vasanthi','codegnan','data','agents','rag']
new=[i.upper() for i in details]
print(new)
print(*new)

a,*name,c=1,'vasanthi','codegnan','data',34
print(a)
print(name)#in this case we get a list
print(*name)#in this case all of those values are returned side by side
print(c)

a = [15,20,25,30]
#update the list with each value by 5
a = [i+5 for i in a]
print(a)

#get the first letter of each object in collection
data = ['codegnan','agents','rag']
letter = [i[0] for i in data]
print(letter)


#List Comprehensions with if usage
#[expression for item in iterable/range if condition]

#Even numbers from the collection
collection = list(map(int,input("Enter the values").split(',')))
print(collection)
result=[i for i in collection if i%2==0]
print(result)

collection = list(map(int,input("Enter the values").split(',')))
print(collection)
result=list(filter(lambda x:x%2==0 ,collection))
print(result)

#fetch desired values with condition satisfied
final = [i for i in collection if i>10]
print(final)

#List comprehensive with if-else condition

#[true_value if condition else false_value for item in iterable]
data=[12,3,4,5,22]
print(data)
result=["New" if i%2==0 else "old" for i in data]
print(result)

#Nested comprehensions
#Nested -> one inside another
#[expression for i in iterable for j in iterable2]

a=[(i,j) for i in range(5) for j in range(3)]
print(a)

a=[(i,j) for i in [1,3,5] for j in [4,5,6]]
print(a)

#Multiplication table pattern
c=[i*j for i in range(1,5) for j in range(1,11) if i!=j]
print(c)
print(*c)

colors=['red','blue','black']
sizes=['s','m','l']
dress=[(i,j) for i in colors for j in sizes]
print(dress)

#Nested comprehensions with if condition
#[expression for item1 in iterable for item2 in iterable2 if condition]

#possible pairs
a=[(i,j) for i in range(5) for j in range(1,11) if i!=j]
print(a)

c=[(i,j) for i in range(1,11) for j in range(1,11) if i!=j]
print(c)
print(*c)

#Nested comprehensions woith if-else
#[true_value if condition else false_value for item1 in iterable for item2 in iterable)]

a=[1,3,5,6,7]
b=[2,4,6,8,9]
c=(x+5 if x<y else x for x in a for y in b)
print(c)

#In the above case if we replace[] braces with () we dont get tuple-->generator
#No Tuple Comprehension-->Generator
#Generator--> Generator is a special function which produces one value at a time..a
#we use yield keyword
#normal function

def fname():
    """doc string"""
    return value(s)
    fname()

def fname():
        """Doc String"""
        yield value1
        yield value2
        yield value3
fname()
def fun():
    """Normal Function"""
    return [1,2,4,5,6]
print(fun())
a=fun()
for i in a:
    print(i)

def fun():
    """Generator Function"""
    yield 1
    yield 2
    yield 3
#print(fun())
b=fun()
print(next(b))
print(next(b))
print(next(b))
print(next(b))#stop iteration

def display():
    """subjects covered"""
    yield "python"
    yield "GENAI"
    yield "RAG"
    yield "Agents"
print(display())
print(type(display()))
d=display()
print(next(d))'''



