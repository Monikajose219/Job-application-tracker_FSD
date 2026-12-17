# JobTrack – Job Application Tracker

JobTrack is a full-stack web application built using Django
that helps users organize, manage, and track their job applications
in one centralized dashboard.

## Features

- User registration and login
- Secure user authentication and logout
- Personal job application dashboard
- Add new job applications
- Edit existing job applications
- Delete job applications
- Track application status
- Responsive user interface
- Environment-based configuration

## Technologies Used

### Frontend
- HTML5
- CSS3
- Bootstrap 5
- Bootstrap Icons

### Backend
- Python
- Django

### Database
- SQLite

### Development Tools
- Visual Studio Code
- Git
- GitHub
- Python Virtual Environment

## Installation and Setup

### 1. Download the project

Clone the GitHub repository or download the source code.
Open the project folder in Visual Studio Code.

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

### 3. Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 5. Configure environment variables

Create a local .env file with a unique secret key:

```powershell
python -c "import secrets; from pathlib import Path; Path('.env').write_text('SECRET_KEY=' + secrets.token_urlsafe(64) + '\nDEBUG=True\n', encoding='utf-8')"
```

Run this command only for initial setup.
Keep the .env file private.

### 6. Apply database migrations

```powershell
python manage.py migrate
```

### 7. Run the development server

```powershell
python manage.py runserver
```

Open the application in your browser:

http://127.0.0.1:8000/

## Project Structure

```text
JOB_APPLICATION_TRACKER/
├── config/
├── jobs/
│   ├── migrations/
│   ├── static/
│   ├── templates/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   └── urls.py
├── .env.example
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

## Security

- Django authentication
- CSRF protection
- Environment variables for sensitive configuration
- Private database and secret key excluded from Git

The default setup is intended for local development.
Production deployment requires additional security configuration.

## Future Enhancements

- Job application analytics
- Interview reminders
- Resume management
- Email notifications
- Export application records

## Screenshots

### Login Page
![Login Page](screenshots/login.png)

### Registration Page
![Registration Page](screenshots/register.png)

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Add Job Application
![Add Job Application](screenshots/add-job.png)

### Edit Job Application
![Edit Job Application](screenshots/edit-job.png)

### Delete Confirmation
![Delete Confirmation](screenshots/delete-job.png)

### Mobile Responsive View
![Mobile Responsive View](screenshots/mobile-view.png)

---

## Author

Monika Jose S

Developed as a full-stack web development portfolio project.

---

JobTrack | Your career, organized.


## Live Demo

[Click here to access JobTrack](https://job-application-tracker-fsd.onrender.com)

Note: The application is hosted on Render's free tier.
The first request may take 50 seconds or more.