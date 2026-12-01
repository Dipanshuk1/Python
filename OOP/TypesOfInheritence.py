#1. Single Inheritance:One child inherits from one parent.
class Parent:
    def show(self):
        print("Parent class")

class Child(Parent):
    pass

obj = Child()
obj.show()

#2. Multilevel Inheritance:A class inherits from a child class, creating multiple levels.
class Animal:
    def eat(self):
        print("Eating")

class Mammal(Animal):
    def walk(self):
        print("Walking")

class Dog(Mammal):
    def bark(self):
        print("Barking")

dog = Dog()
dog.eat()
dog.walk()
dog.bark()

#3. Multiple Inheritance: One child inherits from multiple parent classes.
class Father:
    def gardening(self):
        print("Gardening")

class Mother:
    def cooking(self):
        print("Cooking")

class Child(Father, Mother):
    pass

child = Child()
child.gardening()
child.cooking()

#4. Hierarchical Inheritance: Multiple child classes inherit from the same parent.
class Animal:
    def eat(self):
        print("Eating")

class Dog(Animal):
    def bark(self):
        print("Barking")

class Cat(Animal):
    def meow(self):
        print("Meowing")

dog = Dog()
cat = Cat()

dog.eat()
cat.eat()