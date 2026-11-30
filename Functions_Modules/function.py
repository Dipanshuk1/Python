def sum(a,b):
    return a+b

a=sum(5,6)
print("Sum of two numbers is:",a)

#Parameter: Variable defined in the function declaration.
#Argument: Actual value passed when calling the function.
#return → sends a value back to the caller so it can be reused.

def calculate(a,b):
    return  a+b,a-b,a*b

result=calculate(10,5)
print(result)
print("Sum:",result[0])
print("Difference:",result[1])
print("Product:",result[2])
