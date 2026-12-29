
# Guest House Management System

A web-based Guest House Management System developed using Python and Django to simplify and streamline guest house operations.

## Project Overview

The application provides separate interfaces for administrators and employees, enabling efficient management of accommodation facilities, employee activities, maintenance requests, and daily operations.

Administrators can manage employees, bed allocations, washing machines, cleaning schedules, and employee complaints. Employees can access guest house information, view available services, check accommodation details, manage cleaning tasks, and raise maintenance requests.

## Features

### Admin Module
- Secure admin login and logout.
- Centralized admin dashboard.
- Employee management.
- Guest house information management.
- Bed management and allocation.
- Bed assignment and release.
- Washing machine management.
- Washing machine usage history.
- Cleaning schedule creation and assignment.
- Employee complaint management.
- Search and filter complaints by employee, category, and status.
- View complaint details and update statuses.

### Employee Module
- Employee registration and login.
- Personalized employee dashboard.
- View guest house information and facilities.
- Access bed and accommodation information.
- View assigned cleaning tasks.
- Track cleaning task details.
- Raise maintenance requests and complaints.
- Submit issues with category, title, description, and optional photographs.
- View complaint history.
- Track complaint status and progress.

### Notification System
- Dashboard notifications for important activities.
- Notifications for assigned cleaning tasks.
- Notifications related to submitted issues and complaints.
- Centralized visibility of important updates.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Backend Framework | Django |
| Frontend | HTML5, CSS3 |
| Database | SQLite |
| Template Engine | Django Templates |
| Authentication | Django Authentication |
| Version Control | Git & GitHub |
| IDE | Visual Studio Code |

## Installation and Setup

### Prerequisites
- Python 3.10 or later
- pip
- Git
- Visual Studio Code

### 1. Clone the Repository

git clone https://github.com/shalom-m-vishal/Guest-House-Management-Application.git

cd Guest-House-Management-Application

### 2. Create a Virtual Environment

python -m venv venv

Activate on Windows:

venv\Scripts\Activate.ps1

### 3. Install Dependencies

pip install django

Or, if requirements.txt is available:

pip install -r requirements.txt

### 4. Apply Database Migrations

python manage.py makemigrations
python manage.py migrate

### 5. Create an Administrator Account

python manage.py createsuperuser

### 6. Run the Development Server

python manage.py runserver

Open the application:

http://127.0.0.1:8000/

## Application Workflow

1. Start the Django development server.
2. Open the application in a browser.
3. Log in using administrator or employee credentials.
4. Administrators manage employees, beds, washing machines, cleaning schedules, and complaints.
5. Employees access their dashboard and guest house services.
6. Employees view assigned cleaning tasks and submit maintenance requests.
7. Administrators review complaints and update their statuses.
8. Employees track their submitted issues and relevant updates.

## Future Enhancements

- Email notifications.
- Advanced dashboard analytics and reporting.
- Export functionality for management records.
- Improved role-based access control.
- Cloud deployment and automated backups.

## Author

**Mutti Reddy Shalom Vishal**

GitHub: https://github.com/shalom-m-vishal

LinkedIn: https://linkedin.com/in/m-shalom-vishal-a6babb243

## License

This project is developed as a personal software development project for learning and practical application of Python, Django, and full-stack web development.
