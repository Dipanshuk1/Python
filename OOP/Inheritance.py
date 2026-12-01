#Inheritance is an OOP concept that allows one class to acquire the properties and methods of another class.
class Animal:
    def display(self):
        print("Animal")

class Mammal:
    def display(self):
        print("Mammal")

class Dog(Animal,Mammal):
    pass

bruno=Dog()
bruno.display()

#Inheriting attributes and method
class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating")


class Dog(Animal):
    def bark(self):
        print(f"{self.name} is barking")


dog = Dog("Tommy")

dog.eat()
dog.bark()

#super() allows a child class to call methods of its parent class.
class Animal:
    def __init__(self,name):
        self.name=name
    def display(self):
        print(f"Animal name: {self.name}")

class Dog(Animal):
    def __init__(self,name,breed):
        super().__init__(name)
        self.breed=breed
    

dog=Dog("Tommy","Labrador")

dog.display()