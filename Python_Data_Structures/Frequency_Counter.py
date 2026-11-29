num=[]
size=int(input("Enter the size of list:"))
for i in range(size):
    element=int(input("Enter the element:"))
    num.append(element)

j=0
dict={}
for i in range(size):
    if num[i]==num[j]:
        dict[num[i]]=dict.get(num[i],0)+1
    else:
        j=i
        dict[num[i]]=dict.get(num[i],0)+1

print("Original List:", num)
print("Frequency of elements in the list:", dict)

dict1={}
dict1[3]=5
print("Dictionary with specific key-value pair:", dict1)
