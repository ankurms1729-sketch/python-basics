#list is a collection which is ordered and changeable. Allows duplicate members.
#list is written with square brackets.

l=[3,5,7,9]

#append() method is used to add an item to the end of the list.
l.append(11)
print(type(l))
#lenth() method is used to get the number of items in the list.
print("Lenth of list:",len(l))
print(l)

print(l[0])
print(l[1])
print(l[2])
print(l[3])

print(l[-3]) #Negative indexing starts from the end of the list. -1 is the last item, -2 is the second last item and so on.
#print(l[len(l)-3]) #This will give an error because the index starts from 0 and the last index is len(l)-1.

if 7 in l:
    print("7 is present in the list")

else:
    print("7 is not present in the list")

if "arry" in "harry":
    print("aryan is present in the list")
else:
    print("aryan is not present in the list")

print(l[0:3]) #This will print the items from index 0 to index 2. The item at index 3 is not included.
print(l[1:4]) #This will print the items from index 1 to index

print(l[1:3:2]) # jump will print the items from index 0 to index 2. The item at index 3 is not included.

#lsit comprehension is a concise way to create lists. It consists of brackets containing an expression followed by a for clause, then zero or more for or if clauses. The expression can be anything, meaning you can put in all kinds of objects in lists. The result will be a new list resulting from evaluating the expression in the context of the for and if clauses which follow it. 
l= [i*i for i in range(4)]
print(l)
