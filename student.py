
from file_handler import read_students, save_students


# 1. Add Student
def add_student():
    students = read_students()

    try:
        student_id = input("Enter Student ID: ").strip()

        if not student_id:
            print("Student ID cannot be empty.")
            return

        if any(s["id"] == student_id for s in students):
            print("Student ID already exists.")
            return

        name = input("Enter Student Name: ").strip()
        age = int(input("Enter Age: "))
        course = input("Enter Course: ").strip()
        email = input("Enter Email: ").strip()

        if not name or not course or not email:
            print("Fields cannot be empty.")
            return

        if age <= 0:
            print("Age must be positive.")
            return

        student = {
            "id": student_id,
            "name": name,
            "age": str(age),
            "course": course,
            "email": email
        }

        students.append(student)

        if save_students(students):
            print("Student added successfully!")

    except ValueError:
        print("Please enter a valid age.")


# 2. View All Students
def view_students():
    students = read_students()

    if not students:
        print("No student records found.")
        return

    print("\n================ STUDENT RECORDS ================")

    for s in students:
        print("-" * 40)
        print("ID:", s["id"])
        print("Name:", s["name"])
        print("Age:", s["age"])
        print("Course:", s["course"])
        print("Email:", s["email"])


# 3. Search Student
def search_student():
    students = read_students()

    student_id = input("Enter Student ID to search: ").strip()

    for s in students:
        if s["id"] == student_id:
            print("\nStudent found!")
            print("-" * 40)
            print("ID:", s["id"])
            print("Name:", s["name"])
            print("Age:", s["age"])
            print("Course:", s["course"])
            print("Email:", s["email"])
            return

    print("Student not found.")


# 4. Update Student
def update_student():
    students = read_students()

    student_id = input("Enter Student ID to update: ").strip()

    for s in students:
        if s["id"] == student_id:

            name = input("New Name (press Enter to skip): ").strip()
            age = input("New Age (press Enter to skip): ").strip()
            course = input("New Course (press Enter to skip): ").strip()
            email = input("New Email (press Enter to skip): ").strip()

            if age:
                try:
                    new_age = int(age)

                    if new_age <= 0:
                        print("Age must be positive.")
                        return

                except ValueError:
                    print("Invalid age. Update cancelled.")
                    return

            if name:
                s["name"] = name

            if age:
                s["age"] = str(new_age)

            if course:
                s["course"] = course

            if email:
                s["email"] = email

            if save_students(students):
                print("Student updated successfully!")

            return

    print("Student not found.")


# 5. Delete Student
def delete_student():
    students = read_students()

    student_id = input("Enter Student ID to delete: ").strip()

    updated_students = [
        s for s in students if s["id"] != student_id
    ]

    if len(updated_students) == len(students):
        print("Student not found.")
        return

    if save_students(updated_students):
        print("Student deleted successfully!")
