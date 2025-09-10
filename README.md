# Task Management Web Application

A **Django-based Task Management Web App** that allows users to efficiently manage personal tasks with secure login, task organization, and file uploads.

## Features

- **User Authentication:** Secure registration and login functionality.
- **Task Management:** 
  - Add new tasks with deadlines.
  - Mark tasks as complete or incomplete.
  - Update or delete existing tasks.
- **File Uploads:** Attach files to tasks for better organization.
- **Task Status Separation:** Clear display of tasks based on their completion status.
- **Secure Access:** Only logged-in users can access and manage their tasks.

## Technologies Used

- **Backend:** Django, Python
- **Frontend:** HTML, CSS, Django Templates
- **Database:** SQLite (default for Django)
- **Forms & Models:** Django Forms and Models to handle input and data storage

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Nithisha29/Task-Management-Django.git
   cd Task-Management-Django

2.Create and activate a virtual environment:
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate

3.Install dependencies:
pip install -r requirements.txt

4.Run migrations:
python manage.py migrate

5.Start the development server:
python manage.py runserver

6.Access the app:
Open your browser and go to http://127.0.0.1:8000/
