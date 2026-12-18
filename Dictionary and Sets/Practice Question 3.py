# WAP to enter marks of 3 subjects from the user and store them in a dictionary

marks = {}

x = int(input("Enter marks for physics:"))
x = int(input("Enter marks for Maths:"))
x = int(input("Enter marks for Chemistry:"))

marks.update({"Physics": x})
marks.update({"Maths": x})
marks.update({"Chemistry": x})

print(marks)