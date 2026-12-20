class student():
    def __init__(self):
         print("Hey I am a student")
    name="Ankit"
    Class="10th"
    roll_no=23

    def info(self):
        print("Name:",self.name)
        print("Class:",self.Class)
        print("Roll No:",self.roll_no)

s1=student()
s1.name="Rahul"
s1.Class="12th"
s1.roll_no=27
s1.info()
s2=student()

s2.name="Rohit"
s2.Class="7th"
s2.roll_no=67
s2.info()
