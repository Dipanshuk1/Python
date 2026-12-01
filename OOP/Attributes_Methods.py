class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    def display(self):
        print(self.name)

emp1=Employee("Auston",24)
emp1.display()

#Instance attributes belong to individual objects.
#Instance method:A method that operates on an individual object and typically receives self.

#Class Attributes vs Instance Attributes:Class attributes are shared at the class level, while instance attributes belong to individual objects.

class Employee:
    company="CDSL"
    def __init__(self,name,age,salary):
        self.name=name
        self.age=age
        self.salary=salary

emp2=Employee("George",23,70000)
print(emp2.company)
print(Employee.company)
print(emp2.salary)