from student import (
	add_student,
	view_students,
	search_student,
	update_student,
	delete_student
)

from file_handler import initialize_file

def main():
	initialize_file()
	while True:
		print("\n=======================================")
		print(" 	STUDENT RECORD MANAGEMENT		")
		print(" 1.Add Student")
		print(" 2.View All Students")
		print(" 3.Search Student")
		print(" 4.Update Student")
		print(" 5.Delete Student")
		print(" 6.Exit")
		print("=================================")

		try:
			choice = int(input("Enter your choice: ").strip())
			if choice == 1:
				add_student()
			elif choice == 2:
				view_students()
			elif choice == 3:
				search_student()
			elif choice == 4:
				update_student()
			elif choice == 5:
				delete_student()
			elif choice == 6:
				print("Thank you for using Student Management System!")
				break
			else:
				print("Invalid choice. Please select 1 to 6.")
		except ValueError:
			print("Please enter a valid menu number.")
		except Exception as e:
			print("Unexpected error:", e)


if __name__ == "__main__":
	main()










