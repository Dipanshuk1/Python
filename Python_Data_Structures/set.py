#set is unordered collection of unique elements,mutable, No indexing and iterable.
numbers = {10, 20, 30, 20, 10}

print(numbers)

a={1, 2, 3}
b={3, 4, 5}

a.add(4)
a.remove(2) #throws error if element not found
a.discard(10) #does not throw error if element not found

print(a.union(b))
print(a.intersection(b))
print(a.difference(b))
print(a.symmetric_difference(b)) #Elements not common

emails = [
    "a@gmail.com",
    "b@gmail.com",
    "a@gmail.com",
    "c@gmail.com"
]

unique_emails = set(emails)

print(unique_emails)

for email in unique_emails:
    print(email)