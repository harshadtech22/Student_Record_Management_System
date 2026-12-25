import csv
import os

FILE_NAME = "student.csv"

FIELDS = ["id", "name", "age", "course", "email"]

def initialize_file():
	if not os.path.exists(FILE_NAME):
		with open(FILE_NAME, "w", newline="") as file:
			writer = csv.DictWriter(file, fieldnames=FIELDS)
			writer.writeheader()

def read_students():
	initialize_file()
	
	try:
		with open(FILE_NAME, "r", newline="") as file:
			reader = csv.DictReader(file)
			return list(reader)

	except (OSError, csv.Error) as e:
		print("File reading error:", e)
		return []

def save_students(students):
	try:
		with open(FILE_NAME, "w", newline="") as file:
			writer = csv.DictWriter(file, filenames=FIELDS)
			writer.writerheader()
			writer.writerrows(students)
		return True
	except (OSError, csv.Error) as e:
		print("File writing error:", e)
		return False