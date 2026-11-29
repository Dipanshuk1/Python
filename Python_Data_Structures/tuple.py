#tuple is ordered and immutable data structure in python
tuple1=(1,"hindi",3.14,True)
print(tuple1)

rgb = (255, 0, 0)
location = (28.61, 77.20)
days = ("Monday", "Tuesday", "Wednesday")

print(days[0])

fruits = ("apple", "banana", "mango")
for fruit in fruits:
    print(fruit)

print("\n")

# Create
t = (10, 20, 30)

# Access
print(t[0])

# Negative indexing
print(t[-1])

# Slicing
print(t[0:2])

# Length
print(len(t))

# Count
print(t.count(10))

# Index
print(t.index(20))

# Loop
for item in t:
    print(item)

# Unpacking
a, b, c = t

# List to tuple
x = tuple([1, 2, 3])

# Tuple to list
y = list((1, 2, 3))

# Single element tuple
single = (5,)

#tuple packing
student = "Rahul", 21, "Computer Science"

print(student)

#tuple unpacking
student = ("Rahul", 21, "Computer Science")
name, age, course = student
print(name)
print(age)
print(course)

#tuple concatenation
tuple2 = (1, 2, 3)
tuple3 = (4, 5, 6)
tuple4 = tuple2 + tuple3
print(tuple4)