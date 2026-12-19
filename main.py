class Student:
    def __init__(self, name, course):
        self.name = name
        self.course = course

    def display(self):
        print(self.name)
        print(self.course)

student = Student("Kushagra", "Cybersecurity")
student.display()