#Encapsulation is one of the four pillars of OOP.It means combining data (variables) and methods (functions) inside a class 
# and controlling how that data is accessed or modified.
class Student:
    def __init__(self,name,age):
        self.__name=name
        self.__age=age
    def display(self):
        print(f"My name is {self.__name} and age is {self.__age}")

st1=Student("Dipanshu",24)
#print(st1.__name) #this will show error because private variables can not be directly accessed.
st1.display()

#print(dir(st1))
#print(st1._Student__name)

#Encapsulation using Getter and Setter
class BankAccount:
    def __init__(self,name,balance):
        self.__name=name
        self.__balance=balance

    def getBalance(self):
        return self.__balance

    def setBalance(self,amount):
        if(amount>0):
            self.__balance=amount
        else:
            print("Enter a valid amount.")

account1=BankAccount("Satyam",5000)
print(account1.getBalance())
account1.setBalance(10000)
print(account1.getBalance())



