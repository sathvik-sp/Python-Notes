class Student:

    # Parameterized Constructor
    def __init__(self, name="Unknown", age=0):
        self.name = name
        self.age = age

    # Instance Method
    def display(self):
        print("Name :", self.name)
        print("Age  :", self.age)


# Default Constructor (using default arguments)
student1 = Student()

print("Student 1 Details")
student1.display()

print()

# Parameterized Constructor
student2 = Student("Rahul", 21)

print("Student 2 Details")
student2.display()