class Student:

    def __init__(self):
        print("Default Constructor")

    def __init__(self, name):
        print("Parameterized Constructor")
        self.name = name

student = Student("Rahul")