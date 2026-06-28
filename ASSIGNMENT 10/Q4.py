
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks


    def calculate_grade(self):
        if self.marks >= 40:
            return "Pass"
        else:
            return "Fail"
    def display_details(self):
        print("Name :", self.name)
        print("Marks:", self.marks)
        print("Grade:", self.calculate_grade())
        print("")


student1 = Student("Arham", 88)
student2 = Student("Danish", 74)
student3 = Student("Farhan", 45)

student1.display_details()
student2.display_details()
student3.display_details()