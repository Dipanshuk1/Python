#Types of Function Arguments
#Positional arguments:Values are assigned based on position.
def introduce(name,age):
    print(f"My name is {name} and age is {age}")

introduce("Rahul",23)

#Keyword arguments:You specify the parameter names.Here, the order doesn't matter because we explicitly specify names.
def introduce(name,age):
    print(f"My name is {name} and age is {age}")

introduce(age=23,name="Dipanshu")

#Default Arguments
def introduce(age,name="Unknown"):
    print(f"My name is {name} and age is {age}")

introduce(23)