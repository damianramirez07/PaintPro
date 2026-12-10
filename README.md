# PaintPro
Web application for residential and commercial painting businesses.

# Overview
PaintPro is a web application designed to help painting companies organize and support daily operations. The app provides a centralized platform for managing project, customers, crews and project estimates.

# Features
* Dashboard includes project stats and statuses
* Create, edit, delete projects/customers
* Add/update crew members
* Create estimates
* Automatically calculate total costs
* User Authentication

# Technology
Python, Django, HTML, SQLite, Docker

## Getting Started with Docker (Recommended)

### Prerequisites
- Git
- Docker Desktop

### Step 1: Clone Repository

```bash
git clone https://github.com/damianramirez07/PaintPro.git
cd PaintPro
```

### Step 2: Start Application
Open Docker Desktop and Run:

```bash
docker compose up --build -d
```

### Step 3: Create a User
```bash
docker compose exec web python manage.py createsuperuser
```
Follow prompts to create username/password. 

### Step 4: Access the Application
Open a web browser and navigate to:
[http://localhost:8000/](http://localhost:8000/)

Log in using account created.

### Stop the Application
```bash
docker compose down
```

## Running App Locally
If Docker is unavailable, the app can be run locally using Python.
From the PaintPro directory, create and activate a virtual environment (Windows Powershell):

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Install dependencies and start the application:
```bash 
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Open a web browser and navigate to:
[http://localhost:8000/](http://localhost:8000/)

# Security Controls
- User Authentication
- Password hashing
- CSRF protection
- Restricted access to authenticated users

# Automated Testing
The application includes 17 automated tests that include authentication, app function, input validation, and unauthorized access.

Run tests locally:
```bash
python manage.py test core.tests -v 2
```

Run tests with Docker:
```bash
docker compose exec web python manage.py test core.tests -v 2
```
Github Actions is setup to automatically run tests when changes are pushed to the main branch

## Developer
Damian Ramirez



