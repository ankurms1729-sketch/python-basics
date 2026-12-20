dic={
    "Ankur": "Human Being",
    "spoon": "utensil",
    "car": "vehicle",
}
print(dic["Ankur"]) # prints the value associated with the key "Ankur" in the dictionary dic, which is "

info= {
    "name": "Ankur",
    "age": 25,
    "city": "New York"
    }

# print(info["name1"]) # prints the value associated with the key "name" in the dictionary info, which is "Ankur".
print(info.get("name1")) # This will return None because there is no key "name1" in the dictionary info. To avoid this error, you can use the get method, like this: info.get("name1"), which will return None if the key is not found instead of raising an error.
print(info.items()) # prints a view object that displays a list of dictionary's key-value tuple pairs. The output will be dict_items([('name', 'Ankur'), ('age', 25), ('city', 'New York')]) which shows the key-value pairs in the dictionary info.
for key, value in info.items():
    print(key, value) # prints each key-value pair in the dictionary info. The output will be "name Ankur", "age 25", and "city New York" on separate lines.