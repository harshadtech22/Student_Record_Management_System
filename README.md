# Student Management System – Web Application

A full-stack Student Management System developed using Python Flask, HTML, CSS and JavaScript. This application allows users to manage student records through an interactive web interface with CSV-based data storage.

## Live Demo

🌐 **Live Website:** Add your deployed Render URL here.

📂 **GitHub Repository:(https://github.com/harshadtech22/Student_Record_Management_System_Web_Application.git)

## Features

- **Dashboard:** Displays the total number of registered students.
- **Add Student:** Add new student records through a web form.
- **View Students:** Display all student records in a structured table.
- **Search Students:** Search student records by ID, name, course or email.
- **Update Student:** Edit existing student information.
- **Delete Student:** Remove student records with confirmation.
- **Live Updates:** Update the student table without reloading the webpage.
- **CSV Data Storage:** Automatically save student information in a CSV file.
- **Input Validation:** Validate student details before saving.
- **REST API Integration:** Connect the frontend with the Flask backend.

## Technologies Used

### Frontend
- HTML5
- CSS3
- JavaScript
- Fetch API

### Backend
- Python
- Flask
- REST APIs

### Data Storage
- CSV Module
- Python File Handling

### Development Tools
- Visual Studio Code
- Git
- GitHub

## Project Structure

```text
Student-Management-System-Web/
│
├── app.py
├── file_handler.py
├── students.csv
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js
```

## Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Directory

```bash
cd Student-Management-System-Web
```

### 3. Create a Virtual Environment

```bash
py -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python app.py
```

### 7. Open the Application

Visit the following address in your browser:

```text
http://127.0.0.1:5000
```

## REST API Endpoints

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | /api/students | Retrieve all students |
| POST | /api/students | Add a new student |
| PUT | /api/students/{id} | Update student details |
| DELETE | /api/students/{id} | Delete a student |

## Data Storage

The application uses a CSV file named `students.csv` to store student records.

The CSV file contains the following fields:

- Student ID
- Student Name
- Age
- Course
- Email

All add, update and delete operations are saved to the CSV file through the Flask backend.

## Deployment

The application can be deployed using Render.

Deployment configuration:

- **Service Type:** Web Service
- **Runtime:** Python 3
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `gunicorn app:app`

After successful deployment, Render provides a public website URL.

**Storage Note:** The default Render filesystem is ephemeral. Changes to CSV files may be lost when the service restarts or redeploys. Persistent storage or a database is required for reliable long-term data storage.

## Future Improvements

- User authentication and login system.
- Admin dashboard.
- Database integration using SQLite or PostgreSQL.
- Student profile management.
- Export student records to CSV and PDF.
- Improved security and input validation.

## Author

**Harshad Prasad**

Python Developer | Computer Science Engineering Student

## License

This project is available for educational and learning purposes.
