class Employee:
    employee_count = 0
    def __init__(self, name, emp_id, salary):
        self.__name = name       
        self.emp_id = emp_id
        self.salary = salary
        Employee.employee_count += 1
# Encapsulation
    def display(self):
        print("Name:", self.__name)
        print("Employee ID:", self.emp_id)
        print("Salary:", self.salary)
# Polymorphism - will be overridden
    def details(self):
        print("Employee Details")
# Static Method
    @staticmethod
    def get_employee_count():
        return Employee.employee_count
# Class Method
    @classmethod
    def get_count(cls):
        return cls.employee_count
# Operator Overloading
    def __str__(self):
        return f"{self.emp_id} - {self.__name}"
    def __eq__(self, other):
        return self.salary == other.salary
    def __lt__(self, other):
        return self.salary < other.salary
    def __gt__(self, other):
        return self.salary > other.salary
# Inheritance
class Manager(Employee):
ddddddddfdfddddfdd
    def __init__(self, name, emp_id, salary, team_size):
        super().__init__(name, emp_id, salary)
        self.team_size = team_size
# Polymorphism
    def details(self):
        print("Manager Details")
        self.display()
        print("Team Size:", self.team_size)
class Developer(Employee):
    def __init__(self, name, emp_id, salary, programming_language):
        super().__init__(name, emp_id, salary)
        self.programming_language = programming_language
# Polymorphism
    def details(self):
        print("Developer Details")
        self.display()
        print("Programming Language:", self.programming_language)
# Creating objects
m1 = Manager("vasuu", 101, 60000, 5)
d1 = Developer("chinni", 102, 50000, "Python")
# Display Manager details
m1.details()
print()
# Display Developer details
d1.details()
print()
# Static Method
print("Total Employees using Static Method:",
      Employee.get_employee_count())
# Class Method
print("Total Employees using Class Method:",
      Employee.get_count())
print()
# Operator Overloading
print("String representation:", m1)
print("m1 == d1:", m1 == d1)
print("m1 > d1:", m1 > d1)
print("m1 < d1:", m1 < d1)
