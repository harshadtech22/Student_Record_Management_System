from flask import Flask, render_template, request, jsonify  # type: ignore[import-not-found]
from file_handler import read_students, save_students, initialize_file

app = Flask(__name__)

initialize_file()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/students", methods=["GET"])
def get_students():
    students = read_students()
    return jsonify(students)

@app.route("/api/students", methods=["POST"])
def add_student():
    data = request.get_json()

    students = read_students()
    student_id = str(data.get("id", "")).strip()
    name = str(data.get("name", "")).strip()
    age = str(data.get("age", "")).strip()
    course = str(data.get("course", "")).strip()
    email = str(data.get("email", "")).strip()

    if not all([student_id, name, age, course, email]):
        return jsonify({"message:" "All fields are required."}), 400
    try:
        age_number = int(age)
        if age_number <= 0:
            raise ValueError
    except ValueError:
        return jsonify({"message": "Enter a vaild positive age."}), 400

    if any(s["id"] == student_id for s in students):
        return jsonify({"message": "Student ID already exists."}), 409
    student = {
        "id": student_id,
        "name": name,
        "age": str(age_number),
        "course": course,
        "email": email
    }

    students.append(student)

    if save_students(students):
        return jsonify({"message": "Student added successfully!"}), 201

    return jsonify({"message": "Unable to save student."}), 500


# Update student
@app.route("/api/students/<student_id>", methods=["PUT"])
def update_student(student_id):
    data = request.get_json()
    students = read_students()

    for student in students:
        if student["id"] == student_id:

            name = str(data.get("name", "")).strip()
            age = str(data.get("age", "")).strip()
            course = str(data.get("course", "")).strip()
            email = str(data.get("email", "")).strip()

            if not all([name, age, course, email]):
                return jsonify({"message": "All fields are required."}), 400

            try:
                age_number = int(age)
                if age_number <= 0:
                    raise ValueError
            except ValueError:
                return jsonify({"message": "Enter a valid positive age."}), 400

            student["name"] = name
            student["age"] = str(age_number)
            student["course"] = course
            student["email"] = email

            if save_students(students):
                return jsonify({"message": "Student updated successfully!"})

            return jsonify({"message": "Unable to update student."}), 500

    return jsonify({"message": "Student not found."}), 404
@app.route("/api/students/<student_id>", methods=["DELETE"])
def delete_student(student_id):
    students = read_students()

    updated_students = [
        s for s in students if s["id"] != student_id
    ]

    if len(updated_students) == len(students):
        return jsonify({"message": "Student deleted successfully!"})

    return jsonify({"message": "Unable to delete student."}), 500

if __name__ == "__main__":
    app.run(debug=True)