name: str = "Dipanshu"

def add(a: int, b: int) -> int:
    return a + b

result = add(10, 20)
print(result)

#Type Hints with Different Data Types
def Student(name: str, age: int, mark: float) -> str:
    return f"{name} is {age} years old and scored {mark}"

print(Student("Rahul", 22, 85.5))

#Type Hints with Lists
def student(marks: list[int])->int:
    return sum(marks)

print(student([27,34,49,32,45]))