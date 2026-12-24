class Student:
    college_name = "JUIT"

    def __init__(self, Name, Marks) :
        self.Name = Name
        self.Marks = Marks
        print("Adding new student in database..")

s1 = Student("Karan", 97)
print(s1.Name, s1.Marks)