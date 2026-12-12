#Constructors in Python: Welcome Message with Student Name
name = input()
class Student:
    def __init__(self):
        self.a = name
    def show(self):
        print("This is non-parameterized constructor")
        print("Welcome,", self.a)
s = Student()
s.show()