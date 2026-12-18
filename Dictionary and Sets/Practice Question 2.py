# you are given a list of subjects for students assume one classroom is required for 1 subject how many classrooms are required for the same 
# "python", "java", "python", "C++", "python
subjects = ["python", "java", "python", "C++", "python"]

classrooms = len(set(subjects))

print(classrooms)