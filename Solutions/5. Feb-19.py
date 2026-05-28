
# // Student Data Manager
# // Description : Store data for 5 students using dictionaries, print topper, class average, and assign grades.

# Creating a list to store student data
students = []
# Taking input for 5 students
for i in range(5):
    name = input(f"Enter name of student {i + 1}: ")
    marks = float(input(f"Enter marks of student {i + 1}: "))
    students.append({"name": name, "marks": marks})
# Finding the topper and calculating class average
total_marks = 0
topper = students[0]
for student in students:
    total_marks += student["marks"]
    if student["marks"] > topper["marks"]:
        topper = student
class_average = total_marks / len(students)
# Assigning grades based on marks
for student in students:
    if student["marks"] >= 90:
        student["grade"] = "A"
    elif student["marks"] >= 80:
        student["grade"] = "B"
    elif student["marks"] >= 70:
        student["grade"] = "C"
    elif student["marks"] >= 60:
        student["grade"] = "D"
    else:
        student["grade"] = "F"
# Printing the topper, class average, and student details
print(f"Topper: {topper['name']} with marks {topper['marks']}")
print(f"Class Average: {class_average}")
print("Student Details:")
for student in students:
    print(f"Name: {student['name']}, Marks: {student['marks']}, Grade: {student['grade']}")


    
    