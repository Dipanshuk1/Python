#Polymorphism means “many forms.” It allows the same method, function, or operator to behave differently depending on the object or data it is working with.
#1. Polymorphism through Method Overriding:A child class provides its own implementation of a method already defined in the parent
class Animal:
    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

class Cat(Animal):
    def sound(self):
        print("Cat meows")

dog = Dog()
cat = Cat()

dog.sound()
cat.sound()

#2. Polymorphism with a Common Interface:Different classes can have the same method name but different implementations.
class Car:
    def start(self):
        print("Car starts with a key")

class Bike:
    def start(self):
        print("Bike starts with a button")

def start_vehicle(vehicle):
    vehicle.start()

start_vehicle(Car())
start_vehicle(Bike())

#3. Polymorphism with Built-in Functions:Python's built-in functions can work with different data types.
print(len("Hello"))
print(len([10, 20, 30]))
print(len((1, 2, 3, 4)))

#4. Polymorphism with Operators (Operator Overloading):The same operator can perform different operations depending on the data type.
print(10 + 20)
print("Hello " + "World")
print([1, 2] + [3, 4])