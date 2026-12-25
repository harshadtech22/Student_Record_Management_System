from file_handler import read_students, save_students

def add_student():
	students = read_students()
	
	try:
		student_id = input("Enter Student ID: ").strip()
		
		if not student_id:
			print("Student ID Cannot be empty.")
			return

		if any(s["id"] == student_id for s in students):
			print("Student ID already exists.")
			return

		name = input("Enter Student Name: ").strip()
		age = int(input("Enter age: "))
		course = input("Enter Course: ").strip()
		email = input("Enter Email: ").strip()
	
		if not name or not course or not email:
			print("Fields cannot be empty.")
			retutn
		if age <= 0:
			print("Age must be positive.")
			return

		student = {
			"id": student_id,
			"name": name,
			"age":age,
			"course":course,
			"email":email
		}
		students.append(student)
		
		if save_students(students):
			print("Student added successfully!")
	except ValueError:
		print("Pls Enter a vaild age.")

def view_students():
	students = read_students()

	if not students:
		print("No student records found.")
		return
	print("\n=================STUDENT RECORDS =======================")

	for s in students:
		print("-" * 40)
		print("ID:", s[id])
		print("Name:", s["name"])
		print("Age:", s["age"])
		print("Course:", s["course"])
		print("Email:",s["email"])
		
































