countries=["India", "USA", "UK", "Australia", "Canada"]

temp=list(countries) #This will create a new list that is a copy of the original list. The original list will not be modified.
temp.append("Germany") #This will add "Germany" to the end of the temp list. The original list will not be modified.
print(temp)
temp[0]="France" #This will change the first item of the temp list to "France". The original list will not be modified.
print(temp)
temp.pop(3) #This will remove the item at index 3 from the temp list. The original list will not be modified.
print(temp)
countries=tuple(temp) #This will convert the list to a tuple. The original list will not be modified.
print(countries)

# countries.append("Italy") #This will give an error because tuples are immutable, which means that they cannot be modified after they are created. You cannot add, remove or change items in a tuple.
# print(countries)

tuple1=(3,5,6,7,8,12,45,)

tuple2=(23,28,34,45,56,67,78)

tuple3=tuple1+tuple2 #This will create a new tuple by concatenating the two tuples. The original tuples will not be modified.
print(tuple3)

#count method is used to get the number of occurrences of the specified value. If the value is not found, it will return 0.
print(tuple3.count(45)) #This will return the number of occurrences of 45 in the tuple3.

#index method is used to get the index of the first occurrence of the specified value. If the value is not found, it will raise a ValueError.
print(tuple3.index(45)) #This will return the index of the first occurrence of 45 in the tuple3. If 45 is not found, it will raise a ValueError.   

print(tuple3.index(3,67,8)) #This will return the index of the first occurrence of 2 in the tuple3 starting from index 67 to index 8. If 2 is not found, it will raise a ValueError.
    