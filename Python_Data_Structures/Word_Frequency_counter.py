word="python is easy and python is powerful"
dict={}
for i in word.split():
    dict[i]=dict.get(i,0)+1

print("Original String:", word)
print("Frequency of words in the string:", dict)