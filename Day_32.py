s={1,2,5,6,2,1}
s2={2,4,6,8}
# add=s+s2
# print(add) # This will raise a TypeError because sets do not support the + operator.

print(s.union(s2)) # prints the union of sets s and s2, which is a set containing all unique elements from both sets.   
s.update(s2) # updates set s1 with the union of s1 and s2.
print(s,s2) # prints the updated set s1 which now contains all unique elements from both

cities = {"New York", "Los Angeles", "Chicago"}
cities2 = {"Chicago", "Houston", "Phoenix"}
print(cities.intersection(cities2)) # prints the intersection of sets cities and cities2, which is a set containing only the elements that are present in both sets. In this case, it will print {"Chicago"} since it is the only common element between the two sets.  
print(cities.issuperset(cities2)) # checks if set cities is a superset of set cities2, which means that all elements of cities2 are also present in cities. In this case, it will return False since cities does not contain all elements of cities2.   
print(cities.issubset(cities2)) # checks if set cities is a subset of set cities2, which means that all elements of cities are also present in cities2. In this case, it will return False since cities contains elements that are not present in cities2.  
cities.remove("Los Angeles") # removes the element "Los Angeles" from the set cities. If "Los Angeles" is not present in the set, it will raise a KeyError.
print(cities) # prints the updated set cities after removing "Los Angeles". The output will be {"New York", "Chicago"} since "Los Angeles" has been removed from the set.   
cities.add("San Francisco") # adds the element "San Francisco" to the set cities. If "San Francisco" is already present in the set, it will not be added again since sets do not allow duplicate elements.
print(cities) # prints the updated set cities after adding "San Francisco". The output will

cities.find("Chicago") # This will raise an AttributeError because sets do not have a find method. To check if an element is in a set, you can use the 'in' keyword instead, like this: "Chicago" in cities.