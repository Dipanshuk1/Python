student = {
    "name": "Rahul",
    "age": 22,
    "course": "Python"
}

print(student["name"])
print(student["age"])

print(student.get("course"))
print(student.get("address", "Not Found")) #returns default value if key not found

student["marks"] = 90
student.pop("age")
student.update({"num": 23, "marks": 95})
print(student)

print(student.keys())
print(student.values())
print(student.items())
#student.clear() #removes all items from dictionary

#loop through dictionary
for key in student:
    print(key)      #By default, this iterates through dictionary keys.

for key, value in student.items():
    print(key, value)