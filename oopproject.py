class Employee:
    employee_count=0
    """employee name as private attribute"""
    def __init__(self,employee_id,name,salary):
        self.employee_id=employee_id
        self.__name=name
        self.salary=salary
        Employee.employee_count += 1  
    def display(self):
        print(f'Employee ID is {self.employee_id}')
        print(f'Employee name is {self.__name}')
        print(f'Employee salary is {self.salary}')
    def details(self):
        print(f'Employee ID is {self.employee_id}')
        print(f'Employee name is {self.__name}')
        print(f'Employee salary is {self.salary}')
    @staticmethod
    def get_employee_count():
        print(Employee.employee_count)
    @classmethod
    def get_employees_count(cls):
        return cls.employee_count
    def __str__(self):
        return f'Employee ID is {self.employee_id},Employee name is {self.__name},Employee salary is {self.salary}'
    def __eq__(self,other):
        return self.salary==other.salary
    def __It__(self,other):
        return self.salary<other.salary
    def __gt__(self,other):
        return self.salary>other.salary  
        
class Manager(Employee):
    def __init__(self,employee_id,name,salary,team_size):
        self.team_size=team_size
        super().__init__(employee_id,name,salary)
    def details(self):
        super().details()
        print(f'The team size is {self.team_size}')
class Developer(Employee):
    def __init__(self,employee_id,name,salary,programming):
        self.programming=programming
        super().__init__(employee_id,name,salary )
    def details(self):
        super().details()
        print(f'Developer programming is {self.programming}')
    
    

emp1=Employee(101,'Lakshmi',25000)
print(emp1.employee_id)
print(emp1._Employee__name)
print(emp1.salary)
emp1.display()
emp1.details()
emp2=Manager(102,'prasanna',2500,5)
emp2.details()
emp3=Developer(103,'manimala',25000,"python")
emp3.details()
#print(dir(Employee))
Employee.get_employee_count()
print(f"Total employees are {Employee.employee_count}")
print(Employee.get_employees_count())
print(emp1.__str__())
print(emp1.__eq__(emp2))
print(emp2.__It__(emp3))
print(emp2.__gt__(emp3))









































