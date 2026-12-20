letter="Hey my name is {} I am form {}"
country=input("Enter your country name: ")
name=input("Enter your name: ")
print(letter.format(name,country))

#But

print(f"Hey my name is {name} I am form {country}")