'''
File Handling ,Error Handling(try,except,finally)-->OOP-->Regular Expressions

#store the data -->Files(.txt files)-->open
#File modes-->'r','w','a'abs

#Default file mode-->open("file_name.txt",'r')#default we have 'r'abs
file = open('example.txt')
#print(file)
#print(file.read())#returns entire text from the file
#print(file.read(10))#we can also mention the size
#print(file.readlines())#returns a list
#a=file.readlines()
#print(len(a))
print(file.readline())#returns single line from the file'''

#Check weather the file exists or not
import os
'''if os.path.exists('example.txt'):
    f=open('example.txt').read()
    print(f)
    print(f'File is already present')
else:
    print("File not found")

#checking the file and its size
file_path = "example.txt"
if os.path.exists(file_path):
    print(f'File size is {os.path.getsize(file_path)}bytes')
    print(f'File Absolute path is {os.path.abspath(file_path)}')
else:
    print('File not found')

#w mode --> it will automatically creates a file and if same file name is present it
#overrides the content in previous file
a = open('agents.txt','w')
print(a)
a.write("AAA-HYD-001 students are good and cool.")
a.write("\n yes it is true")
a.writelines("Agentic AI is the big thing happening.\t The world is processing")
a.close()

a=open('example.txt','w')
a.write("\n yes it is true")
a.writelines("Agentic AI is the big thing happening.\t The world is processing")
a.close()

#if the file is already present 'w' mode will override the content
#we can use with statement
with open('example.txt','w') as file:
    #print(file.read() raises an error)
    print(file)
    file.writelines("Agentic AI is the big thing happening. \t The world is processing")
    #no need to mention close()

#'a' append mode holds the same content in the existing file
with open('example.txt','a') as f:
    print(f)
    f.write("\n Python Agents RAG..")

with open('rag.txt','a') as r:
    print(r)
    r.writelines("Agents,MCP,RAG,GEN AI...")

with open('rag.txt','r+') as d:
    print(d.read())
    d.write('\n Claude,Chatgpt,Copilot....')

import os
d = os.listdir()#returns list of all directories and files
#print(d)
for file in d:
    if file.endswith('.txt'):
        print(file)

#Exception Handling-->program(try,except,finally)
Syntax as below
try:
    base statements(s) which may raise error...
    ...............
except Exception (Error name) as e:
    ..............
finally:
    statements(S) ........

#TypeError,valueError,Index errror,Arithematic Error,Zero division error,attribute errors

try:
    a,b = map(int,input("Enter the values").split(','))
    result = a/b
    print(f'Result is {result}')
except ZeroDivisionError:
    print('Denominators cannot be zero')
except ValueError:
    print('values to be an inmteger format only')
finally:
    print("Anyways this will be printed...")'''

try:
    a,b = map(int,input("Enter the values").split(','))
    result = a/b
    print(f'Result is {result}')
except ZeroDivisionError:
    print('Denominators cannot be zero')
except (ZeroDivisionError,ValueError) as e:
    print(f"The error occured {e}")
finally:
    print("Anyways this will be printed...")
    


