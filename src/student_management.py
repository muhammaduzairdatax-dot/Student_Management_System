import json


# ==========================
# Load Students
# ==========================
def load_students():
    try:
        with open("students.json", "r") as file:
            return json.load(file)
    except:
        return []


# ==========================
# Save Students
# ==========================
def save_students(students):
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)


# Load data when program starts
students = load_students()


# ==========================
# Main Program
# ==========================
while True:

    print("\n" + "=" * 40)
    print("    STUDENT MANAGEMENT SYSTEM")
    print("=" * 40)

    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    # ==========================
    # Add Student
    # ==========================
    if choice == "1":

        name = input("Enter Student Name: ")
        roll = input("Enter Roll Number: ")
        age = input("Enter Age: ")
        course = input("Enter Course: ")

        student = {
            "Name": name,
            "Roll No": roll,
            "Age": age,
            "Course": course
        }

        students.append(student)
        save_students(students)

        print("\n Student Added Successfully!")

    # ==========================
    # View Students
    # ==========================
    elif choice == "2":

        if len(students) == 0:
            print("\n No students found!")

        else:
            print("\n===== Student List =====")

            for student in students:
                print("-" * 30)
                print("Name    :", student["Name"])
                print("Roll No :", student["Roll No"])
                print("Age     :", student["Age"])
                print("Course  :", student["Course"])

    # ==========================
    # Search Student
    # ==========================
    elif choice == "3":

        roll = input("Enter Roll Number to Search: ")

        found = False

        for student in students:

            if student["Roll No"] == roll:

                print("\n Student Found")
                print("-" * 30)
                print("Name    :", student["Name"])
                print("Roll No :", student["Roll No"])
                print("Age     :", student["Age"])
                print("Course  :", student["Course"])

                found = True
                break

        if not found:
            print("\n Student Not Found!")

    # ==========================
    # Update Student
    # ==========================
    elif choice == "4":

        roll = input("Enter Roll Number to Update: ")

        found = False

        for student in students:

            if student["Roll No"] == roll:

                student["Name"] = input("Enter New Name: ")
                student["Age"] = input("Enter New Age: ")
                student["Course"] = input("Enter New Course: ")

                save_students(students)

                print("\n Student Updated Successfully!")

                found = True
                break

        if not found:
            print("\n Student Not Found!")

    # ==========================
    # Delete Student
    # ==========================
    elif choice == "5":

        roll = input("Enter Roll Number to Delete: ")

        found = False

        for student in students:

            if student["Roll No"] == roll:

                students.remove(student)
                save_students(students)

                print("\n Student Deleted Successfully!")

                found = True
                break

        if not found:
            print("\n Student Not Found!")

    # ==========================
    # Exit
    # ==========================
    elif choice == "6":

        print("\n Thank you! Program Closed.")
        break

    else:
        print("\n Invalid Choice!")