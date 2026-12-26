
const form = document.getElementById("studentForm");
const table = document.getElementById("studentTable");

const message = document.getElementById("message");
const totalStudents = document.getElementById("totalStudents");

const searchInput = document.getElementById("searchInput");

const idInput = document.getElementById("studentId");
const nameInput = document.getElementById("studentName");
const ageInput = document.getElementById("studentAge");
const courseInput = document.getElementById("studentCourse");
const emailInput = document.getElementById("studentEmail");

const submitBtn = document.getElementById("submitBtn");
const cancelBtn = document.getElementById("cancelBtn");
const formTitle = document.getElementById("formTitle");

let students = [];
let editingId = null;


// Display messages
function showMessage(text) {
    message.textContent = text;

    setTimeout(() => {
        message.textContent = "";
    }, 3000);
}


// API request helper
async function apiRequest(url, method = "GET", data = null) {

    const options = {
        method: method,
        headers: {
            "Content-Type": "application/json"
        }
    };

    if (data !== null) {
        options.body = JSON.stringify(data);
    }

    const response = await fetch(url, options);
    const result = await response.json();

    if (!response.ok) {
        throw new Error(result.message || "Something went wrong.");
    }

    return result;
}


// Load students
async function loadStudents() {

    try {
        students = await apiRequest("/api/students");

        displayStudents(students);

        totalStudents.textContent = students.length;

    } catch (error) {
        showMessage(error.message);
    }
}


// Display students
function displayStudents(data) {

    table.replaceChildren();

    if (data.length === 0) {
        const row = document.createElement("tr");
        const cell = document.createElement("td");

        cell.colSpan = 6;
        cell.textContent = "No student records found.";

        row.appendChild(cell);
        table.appendChild(row);
        return;
    }

    data.forEach(student => {

        const row = document.createElement("tr");

        [
            student.id,
            student.name,
            student.age,
            student.course,
            student.email
        ].forEach(value => {
            const cell = document.createElement("td");
            cell.textContent = value;
            row.appendChild(cell);
        });

        const actionCell = document.createElement("td");

        const editButton = document.createElement("button");
        editButton.textContent = "Edit";
        editButton.className = "edit-btn";

        editButton.addEventListener("click", () => {
            editStudent(student.id);
        });

        const deleteButton = document.createElement("button");
        deleteButton.textContent = "Delete";
        deleteButton.className = "delete-btn";

        deleteButton.addEventListener("click", () => {
            deleteStudent(student.id);
        });

        actionCell.append(editButton, deleteButton);
        row.appendChild(actionCell);

        table.appendChild(row);
    });
}


// Add or update student
form.addEventListener("submit", async function(event) {

    event.preventDefault();

    const student = {
        id: idInput.value.trim(),
        name: nameInput.value.trim(),
        age: ageInput.value,
        course: courseInput.value.trim(),
        email: emailInput.value.trim()
    };

    try {

        if (editingId === null) {

            await apiRequest("/api/students", "POST", student);

            showMessage("Student added successfully!");

        } else {

            await apiRequest(
                `/api/students/${encodeURIComponent(editingId)}`,
                "PUT",
                student
            );

            showMessage("Student updated successfully!");
        }

        resetForm();
        await loadStudents();

    } catch (error) {
        showMessage(error.message);
    }
});


// Edit student
function editStudent(id) {

    const student = students.find(s => s.id === id);

    if (!student) return;

    editingId = id;

    idInput.value = student.id;
    idInput.disabled = true;

    nameInput.value = student.name;
    ageInput.value = student.age;
    courseInput.value = student.course;
    emailInput.value = student.email;

    formTitle.textContent = "Update Student";
    submitBtn.textContent = "Update Student";

    cancelBtn.hidden = false;

    form.scrollIntoView({ behavior: "smooth" });
}


// Delete student
async function deleteStudent(id) {

    if (!confirm("Are you sure you want to delete this student?")) {
        return;
    }

    try {

        await apiRequest(
            `/api/students/${encodeURIComponent(id)}`,
            "DELETE"
        );

        showMessage("Student deleted successfully!");

        await loadStudents();

    } catch (error) {
        showMessage(error.message);
    }
}


// Reset form
function resetForm() {

    form.reset();

    editingId = null;
    idInput.disabled = false;

    formTitle.textContent = "Add New Student";
    submitBtn.textContent = "Add Student";

    cancelBtn.hidden = true;
}


// Cancel editing
cancelBtn.addEventListener("click", resetForm);


// Search students
searchInput.addEventListener("input", function() {

    const query = searchInput.value.toLowerCase().trim();

    const filteredStudents = students.filter(student => {

        return (
            student.id.toLowerCase().includes(query) ||
            student.name.toLowerCase().includes(query) ||
            student.course.toLowerCase().includes(query) ||
            student.email.toLowerCase().includes(query)
        );

    });

    displayStudents(filteredStudents);
});


// Load data when webpage opens
loadStudents();
