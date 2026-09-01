class Student:
    def __init__(self,name,roll_number,marks,age):
        self.name=name
        self.roll_number=roll_number
        self.marks=marks
        self.age=age
    def display_details(self):
        print(f'student name is{self.name}')
        print(f'roll_number is {self.roll_number}')
        print(f'marks is {self.marks}')
        print(f'age is {self.age}')
while True:
    print("\n1. Display Details")
    print("2. Display Dictionary")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        name = input("Enter the name: ")
        roll_number = int(input("Enter the roll number: "))
        marks = int(input("Enter the marks: "))
        age=int(input("Enter the age:"))
        student = Student(name, roll_number, marks,age)
    elif choice == 2:
        print(student.__dict__)

    elif choice == 3:
        print("Thank you!")
        break

    else:
        print("Invalid choice")

