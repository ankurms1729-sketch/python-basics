#public
class Employee:
    def __init__(self):
        self.name="Harry"

a=Employee()
print(a.name) 

#private 
class Employee:
    def __init__(self):
        self.__name = "Harry2"

a = Employee()

# print(a.__name)  # Error
print(a._Employee__name)