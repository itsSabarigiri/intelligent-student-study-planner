# Student Study Planner - College Project

## 📚 Project Overview
A web-based Student Study Planner application built with Flask that helps students manage their subjects, create study timetables, track tasks and exams, and monitor their academic progress.

## 🎯 Features
1. **User Registration & Login** - Simple authentication system
2. **Subject Management** - Add and view subjects with codes and credits
3. **Study Timetable** - Create daily and weekly study schedules
4. **Task & Exam Management** - Add tasks with deadlines and track completion
5. **Progress Tracking** - View completion percentage and subject-wise progress

## 🛠️ Technologies Used
- **Backend**: Python 3.x, Flask
- **Database**: SQLite3
- **Frontend**: HTML5, CSS3
- **Platform**: Windows
- **Browser**: Google Chrome

## 📁 Project Structure
```
student_planner/
│
├── app.py                      # Main Flask application
├── study_planner.db           # SQLite database (auto-created)
│
├── templates/                  # HTML templates
│   ├── base.html              # Base template
│   ├── login.html             # Login page
│   ├── register.html          # Registration page
│   ├── dashboard.html         # Main dashboard
│   ├── subjects.html          # View subjects
│   ├── add_subject.html       # Add subject form
│   ├── timetable.html         # View timetable
│   ├── add_timetable.html     # Add timetable form
│   ├── tasks.html             # View tasks
│   ├── add_task.html          # Add task form
│   └── progress.html          # Progress tracking
│
└── static/                     # Static files
    └── style.css              # Main stylesheet
```

## 📋 Prerequisites
- Python 3.7 or higher installed
- pip (Python package installer)
- Web browser (Google Chrome recommended)

## 🚀 Installation & Setup

### Step 1: Install Python
1. Download Python from https://www.python.org/downloads/
2. During installation, check "Add Python to PATH"
3. Verify installation: Open Command Prompt and type `python --version`

### Step 2: Install Flask
Open Command Prompt and run:
```bash
pip install flask
```

### Step 3: Download Project Files
1. Extract the project folder to a location (e.g., Desktop)
2. Navigate to the project folder in Command Prompt:
```bash
cd path\to\student_planner
```

### Step 4: Run the Application
```bash
python app.py
```

### Step 5: Access the Application
1. Open Google Chrome
2. Go to: `http://localhost:5000`
3. You should see the login page

## 📖 How to Use

### First Time Setup:
1. Click "Register here" on the login page
2. Create an account with username, email, and password
3. Login with your credentials

### Using the Application:
1. **Dashboard**: View overall statistics and quick actions
2. **Subjects**: Add subjects with subject name, code, and credits
3. **Timetable**: Create weekly study schedule by selecting subject, day, and time
4. **Tasks**: Add assignments, exams, projects with deadlines
5. **Progress**: Track your completion percentage and subject-wise progress

## 🗄️ Database Schema

### Users Table
- id (Primary Key)
- username (Unique)
- password
- email
- created_at

### Subjects Table
- id (Primary Key)
- user_id (Foreign Key)
- subject_name
- subject_code
- credits
- created_at

### Timetable Table
- id (Primary Key)
- user_id (Foreign Key)
- subject_id (Foreign Key)
- day_of_week
- start_time
- end_time
- topic

### Tasks Table
- id (Primary Key)
- user_id (Foreign Key)
- subject_id (Foreign Key)
- task_name
- task_type
- deadline
- status (pending/completed)
- created_at

## 🔧 Troubleshooting

### Issue: "Flask not found"
**Solution**: Run `pip install flask`

### Issue: "Port 5000 already in use"
**Solution**: Change port in app.py:
```python
app.run(debug=True, port=5001)
```

### Issue: Database errors
**Solution**: Delete `study_planner.db` file and restart the application

### Issue: CSS not loading
**Solution**: 
1. Clear browser cache (Ctrl + Shift + Delete)
2. Hard refresh (Ctrl + F5)

## 📝 Important Notes

1. **Security**: This is a college project with basic authentication. NOT production-ready.
2. **Passwords**: Stored in plain text (for simplicity). Real projects use hashing.
3. **Session**: Uses Flask's built-in session management
4. **Database**: SQLite resets when you delete the .db file

## 🎓 For Viva Preparation

### Key Points to Remember:
1. **MVC Pattern**: Models (database), Views (templates), Controllers (routes)
2. **Flask Routes**: Functions decorated with @app.route()
3. **SQLite**: Lightweight database, no separate server needed
4. **Session Management**: Stores user_id to track logged-in users
5. **Progress Calculation**: (Completed tasks / Total tasks) × 100

## 👨‍💻 Author
[Your Name]
College Project - [Year]

## 📄 License
Educational Use Only - College Project
