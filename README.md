
# Student Management System

A web-based Student Management System developed using Django and SQLite.

## Features

- Student Record Management
- Add New Student Records
- View All Student Records
- View Individual Student Details
- Dashboard with Student Statistics
- Course Management Statistics
- Student Information Management
- Admin Login and Authentication

## Technologies Used

- Python
- Django
- SQLite
- HTML
- CSS

## Project Structure
```
Student_Management_System/
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── core/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── static/
│   └── css/
│       └── style.css
├── templates/
│   ├── core/
│   ├── base.html
│   └── ...
├── .gitignore
└── manage.py
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/sidharthshinde4230-hash/Student-Management-System.git
```

### 2. Open the project folder

```bash
cd Student-Management-System
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install django
```

### 6. Apply migrations

```bash
python manage.py migrate
```

### 7. Create an admin account

```bash
python manage.py createsuperuser
```

### 8. Run the project

```bash
python manage.py runserver
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your browser.

## Author

**Sidharth Shinde**
