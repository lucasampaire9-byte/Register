students = {}

def add_student():
    student_id = input("Enter Student ID: ")
    if student_id in students:
        print("Student already exists.")
        return
    name = input("Enter Student Name: ")
    age = input("Enter Student Age: ")
    course = input("Enter Course: ")
    
    students[student_id] = {
        "name": name,
        "age": age,
        "course": course
    }
    print("Student added successfully.\n")

def remove_student():
    student_id = input("Enter Student ID to remove: ")
    if student_id in students:
        del students[student_id]
        print("Student removed successfully.\n")
    else:
        print("Student not found.\n")

def update_student():
    student_id = input("Enter Student ID to update: ")
    if student_id in students:
        name = input("Enter new name: ")
        age = input("Enter new age: ")
        course = input("Enter new course: ")
        
        students[student_id] = {
            "name": name,
            "age": age,
            "course": course
        }
        print("Student updated successfully.\n")
    else:
        print("Student not found.\n")

def list_students():
    if not students:
        print("No students registered.\n")
        return
    
    print("\nList of Students:")
    for student_id, info in students.items():
        print(f"ID: {student_id}, Name: {info['name']}, Age: {info['age']}, Course: {info['course']}")
    print()

def menu():
    while True:
        print("STUDENT REGISTRATION SYSTEM")
        print("1. Add Student")
        print("2. Remove Student")
        print("3. Update Student Information")
        print("4. List All Students")
        print("5. Exit")
        
        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            remove_student()
        elif choice == "3":
            update_student()
        elif choice == "4":
            list_students()
        elif choice == "5":
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Try again.\n")

menu()