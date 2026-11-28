#for loop
for i in range (5):
	print(i)

print()

#while loop
i=7
while i<10:
    print(i)
    i+=1    

#break stops the loop whereas continue skips the current iteration.

#factorial of a number
num=int(input("enter a number: "))
fact=1
for i in range(1,num+1):
	fact*=i
print(fact)