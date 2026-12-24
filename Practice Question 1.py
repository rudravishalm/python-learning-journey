# Create a student class that take name and marks of 3 subjects as arguements in constructor then create a method to print their average

class Student:
    def __init__(self, name, marks) :
        self.name = name
        self.marks = marks

    def get_avg(self) :
        sum = 0
        for val in self.marks :
            sum += val
        print("Hi", self.name, "your average score is:", sum/3)

s1 = Student("Tony Stark", [99, 98, 97])
s1.get_avg()
            