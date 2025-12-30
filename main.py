from database import *

create_table()

while True:
    print("\n====== Student Management System ======")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        age = int(input("Enter age: "))
        course = input("Enter course: ")
        add_student(name, age, course)
        print("✅ Student added successfully")

    elif choice == "2":
        students = view_students()
        if not students:
            print("No records found")
        else:
            print("\nID | Name | Age | Course")
            print("-" * 30)
            for s in students:
                print(f"{s[0]} | {s[1]} | {s[2]} | {s[3]}")

    elif choice == "3":
        sid = int(input("Enter student ID to update: "))
        name = input("Enter new name: ")
        age = int(input("Enter new age: "))
        course = input("Enter new course: ")
        update_student(sid, name, age, course)
        print("✅ Student updated successfully")

    elif choice == "4":
        sid = int(input("Enter student ID to delete: "))
        delete_student(sid)
        print("✅ Student deleted successfully")

    elif choice == "5":
        print("Exiting program...")
        break

    else:
        print("❌ Invalid choice. Try again.")
