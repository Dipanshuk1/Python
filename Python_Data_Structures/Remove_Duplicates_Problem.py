num=[]
size=int(input("Enter the size of list:"))
for i in range(size):
    element=int(input("Enter the element:"))
    num.append(element)

print("Original List:", num)

# Remove duplicates
#num = list(set(num))
ans=[]
for i in num:
    if i not in ans:
        ans.append(i)
print("List after removing duplicates:", ans)