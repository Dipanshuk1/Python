list=["apple",10,14.7,True,"banana"]

print(list)
print(type(list))
print(list[0])

print("\n")

for item in list:
    print(item)

#reverse 
print(list[::-1])

numbers = [10, 20, 30, 20, 20]

numbers.append(40)        # Add at end
numbers.insert(1, 15)     # Insert at specific index
numbers.extend([50, 60])  # Add multiple values

numbers.remove(20)        # Remove value
numbers.pop()             # Remove last item
numbers.pop(0)           # Remove item at index 0

numbers.sort()            # Sort ascending
numbers.reverse()         # Reverse list

print(numbers.count(20))   
print(numbers.index(20))       # Count occurrences of 20
print(numbers)
numbers.clear()                 # Clear the list
print(numbers)