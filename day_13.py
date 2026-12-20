a="Ankur!!!!!!!!!!!!!!!!!!!"
print(len(a)) #This will print the length of the string
print(a.upper()) #This will convert the string to uppercase
print(a.lower()) #This will convert the string to lowercase
print(a.rstrip("!")) #This will remove the exclamation marks from the right end of the string
print(a.replace("Ankur","Raj")) #This will replace "Ankur" with "Raj" in the string
print(a.split("!")) #This will split the string into a list of substrings based on the exclamation mark as a delimiter
b="engineer"
print(b.capitalize() ) #capitalize() method will convert the first character of the string to uppercase and the rest to lowercase
print(b.isalpha()) #isalpha() method will return True if all characters in the string
str1="welcome to the world of python programming"
str2=(str1.upper()) #upper() method will convert the string to uppercase
print(str1.endswith("programming")) #endswith() method will return True if the string ends with the specified suffix
print(str1.isalnum()) #isalnum() method will return True if all characters in the string are alphanumeric
print(str1.islower()) #islower() method will return True if all characters in the string are lowercase
print(str2.isupper()) #isupper() method will return True if all characters in the string are uppercase
print(str1.startswith("welcome")) #startswith() method will return True if the string starts with the specified prefix
print(str1.title()) #title() method will convert the first character of each word to uppercase and the rest to lowercase