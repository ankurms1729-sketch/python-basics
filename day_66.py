class Employee:
    def __init__(self,name):
        self.name=name

    def showDetails(self):
        print(f"The name of The Employee is {self.name}")

emp1=Employee("Ankur")
emp1.showDetails()