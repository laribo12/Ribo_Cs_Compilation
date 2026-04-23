student = {}
name = input("enter your name: ")
age = input("enter your age: ")
favorite_subject = input("enter your favorite subject: ")
student["Student_name"] = name
student["Student_age"] = age
student["Student_favsubject"] = favorite_subject
print(f"\nStudent Record: \nName: {student["Student_name"]} \nAge: {student["Student_age"]} \nFavorite subject: {student["Student_favsubject"]}")