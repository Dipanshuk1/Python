#Use *args when you don't know how many positional arguments will be passed.*args collects multiple positional arguments into a tuple.
def add(*args):
    result=0
    for i in args:
        result+=i
    return result

print(add(10,20))
print(add(2,3,4,5,7))

#**kwargs:**kwargs used to accept multiple keyword arguments.kwargs is a dictionary.
def display_profile(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

display_profile(name="Rahul", age=22, role="Developer")

#Combining Arguments:You can combine normal parameters, *args, and **kwargs.
def demo(name, *args, **kwargs):
    print("Name:", name)
    print("Args:", args)
    print("Kwargs:", kwargs)

demo("Rahul", 10, 20, 30, age=22, city="Delhi")

#The usual ordering is:def function(positional, *args, default=value, **kwargs):

