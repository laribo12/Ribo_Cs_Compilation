from io import TextIOWrapper
import json

def load_file():
    try:
        with open("database.json", "r") as f:
            data = json.load(f)
            if type(data) != list:
                data = []
            return data
    except:
        return []

def save_file(data):
    with open("database.json", "w") as f:
        json.dump(data, f, indent=4)

def add_student(data):
    print("\nAdd Student")
    student = {
        "name": input("Name: "),
        "age": input("Age: "),
        "subject": input("Subject: "),
        "color": input("Color: "),
        "song": input("Song: ")
    }

    data.append(student)
    print("Student added")

def view_students(data):
    print("\nStudents:")
    for s in data:
        print(s["name"], "-", s["age"], "-", s["subject"], "-", s["color"], "-", s["song"])

def update_student(data):
    name = input("Enter name to update: ")

    for s in data:
        if s["name"].lower() == name.lower():
            s["color"] = input("New color: ")
            s["song"] = input("New song: ")
            print("Updated")
            return

    print("Student not found")

def delete_student(data):
    name = input("Enter name to delete: ")

    for s in data:
        if s["name"].lower() == name.lower():
            data.remove(s)
            print("Deleted")
            return

    print("Student not found")

def main():
    data = load_file()

    while True:
        print("\nMENU")
        print("1 Add")
        print("2 View")
        print("3 Update")
        print("4 Delete")
        print("5 Exit")

        choice = input("Choice: ")

        if choice == "1":
            add_student(data)
            save_file(data)

        elif choice == "2":
            view_students(data)

        elif choice == "3":
            update_student(data)
            save_file(data)

        elif choice == "4":
            delete_student(data)
            save_file(data)

        elif choice == "5":
            save_file(data)
            print("Saved. Bye!")
            break

        else:
            print("Invalid choice")

main()