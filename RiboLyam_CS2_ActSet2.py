students = []

for i in range(3):
    name = input("Enter name: ")
    age = input("Enter age: ")
    grade = input("Enter grade: ")

    student = {
        "name": name,
        "age": age,
        "grade": grade
    }

    students.append(student)

print("\nClass Directory:")
for student in students:
    print(f"{student['name']} | Age: {student['age']} | Grade: {student['grade']}")