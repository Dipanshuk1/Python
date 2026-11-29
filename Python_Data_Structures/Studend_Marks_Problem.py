#Create a dictionary containing students and their marks.Calculate:Highest marks, Lowest marks, Average marks, Students who scored more than 80
students = {
    "Rahul": 75,
    "Aman": 92,
    "Priya": 85,
    "Riya": 68,
    "Karan": 78
}
#student={}
#n=int(input("Enter number of students: "))
#for i in range(n):
#    name=input("Enter student name: ")
#    marks=int(input("Enter student marks: "))
#    student[name]=marks

marks = students.values()
highest = max(marks)
lowest = min(marks)
average = sum(marks) / len(students)

print("Highest Marks:", highest)
print("Lowest Marks:", lowest)
print("Average Marks:", average)

print("Students scoring more than 80:")
for name, marks in students.items():
    if marks > 80:
        print(name, marks)