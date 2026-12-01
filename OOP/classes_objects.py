class Student:
    def study(self):
        print("Student is studying.")

student1=Student()
student1.study()

#__init__() — Constructor:The __init__() method initializes an object when it is created.

class Student:
    def __init__(self,name,age):
        self.name=name
        self.age=age

student2=Student("Rahul",23)
print(student2.name)
print(student2.age)