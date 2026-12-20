list= [2,5,6,8,9,10,1,1,3,4,7,1]

print(list)

list.append(12) #append() method is used to add an item to the end of the list.
list.sort(reverse=True) #sort() method is used to sort the list in ascending order. reverse=True will sort the list in descending order.    

print(list)

print(list.index(10)) #index() method is used to get the index of the first occurrence of the specified value. If the value is not found, it will raise a ValueError.   

print(list.count(1)) #count() method is used to get the number of occurrences of the specified value. If the value is not found, it will return 0. 

m=list.copy() #copy() method is used to create a copy of the list. The copy is a new list that contains the same elements as the original list. 
print(m)

list.insert(2, 15) #insert() method is used to insert an item at a specified index. The first parameter is the index and the second parameter is the item to be inserted.
print(list)

m=[900,800,700,600,500,400,300,200,100]
k=[1000,1100,1200,1300,1400,1500,1600,1700,1800]

list.extend(m) #extend() method is used to add the elements of a list (or any iterable) to the end of the current list. The extend() method does not return a new list, it modifies the original list.
print(list)

n=list+m+k #This will create a new list by concatenating the three lists. The original lists will not be modified.
print(n)