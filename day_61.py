class Empolyee:
    def __init__(self,name,id):
        self.name=name
        self.id=id

    def showDetails(self):
        print(f"The name of Empoyee:{self.id} is {self.name}")

class programmer(Empolyee):
     def showLanguage(self):
         print("The default langauge is Python")


e=Empolyee("Rohandas",678)
e.showDetails()

e2=programmer("Ramesh",599)
e2.showDetails()
e2.showLanguage()
