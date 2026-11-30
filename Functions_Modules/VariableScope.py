#local variable
def greet():
    message = "Hello"
    print(message)

greet()

#global variable
name = "Dipanshu"
def greet():
    print(name)

greet()

#Modifying a global variable
count = 0
def increase():
    global count
    count += 1

increase()
print(count)