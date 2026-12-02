#An exception is an error that occurs during program execution.
try:
    num = int(input("Enter number: "))
    result = 100 / num
    print(result)

except ValueError:
    print("Please enter a valid number")

except ZeroDivisionError:
    print("Cannot divide by zero")

else:
    print("Execution successful")

finally:
    print("Program completed")

#raise Keyword
    age = int(input("Enter age: "))

    if age<18:
        raise ValueError("Age must be 18 or above")

#Custom Exceptions
class InvalidAgeError(Exception):
    pass

age = 15

if age < 18:
    raise InvalidAgeError("Not eligible")