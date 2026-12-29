# CareerPilot AI – AI-Powered Job Tracker

CareerPilot AI is a Django-based job tracking application designed to help users discover job opportunities, manage job search preferences, and track their job applications.

The application integrates the **Jooble Job Search API** to retrieve live job opportunities based on user preferences.

## Features

- User Registration and Login
- Personalized Job Search Preferences
- Live Job Search using Jooble API
- Job Filtering based on City and Experience
- Job Application Tracking
- Update Application Status
- User Profile Management
- MySQL Database Integration
- Responsive User Interface

## Technologies Used

**Backend**
- Python
- Django

**Frontend**
- HTML
- CSS

**Database**
- MySQL

**API Integration**
- Jooble Job Search API
- Python Requests

**Other Tools**
- Git
- GitHub
- Python dotenv

## Project Structure

```text
CareerPilot-AI/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── jobs/
│   ├── migrations/
│   ├── templates/jobs/
│   ├── static/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── .gitignore
├── manage.py
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/phulepraj/CareerPilot-AI.git
```

### 2. Navigate to the project folder

```bash
cd CareerPilot-AI
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install Django requests python-dotenv mysqlclient
```

### 6. Configure environment variables

Create a `.env` file in the project root.

Add the following variables using your own credentials:

```env
DJANGO_SECRET_KEY=your_django_secret_key
DB_PASSWORD=your_mysql_password
JOOBLE_API_KEY=your_jooble_api_key
```

### 7. Configure MySQL

Create a MySQL database named:

```sql
CREATE DATABASE careerpilot_db;
```

Configure your MySQL username and other database settings in `config/settings.py` as required.

### 8. Apply migrations

```bash
python manage.py migrate
```

### 9. Run the development server

```bash
python manage.py runserver
```

Open your browser:

```text
http://127.0.0.1:8000/
```

## Future Enhancements

- AI-based job recommendations
- Resume analysis and job matching
- Advanced job search filters
- Application analytics dashboard

## Developer

**Prajakta Phule**

Python Developer | Django | Data Analytics | Software Testing

GitHub: https://github.com/phulepraj

---

*CareerPilot AI – Your next career opportunity starts here.*