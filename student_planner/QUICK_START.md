# QUICK START GUIDE - Student Study Planner

## 🚀 Run This Project in 3 Steps!

### Step 1: Install Flask (One Time Only)
Open Command Prompt (Windows) or Terminal (Mac/Linux) and type:
```bash
pip install flask
```

### Step 2: Navigate to Project Folder
```bash
cd path\to\student_planner
```
**Example:**
```bash
cd C:\Users\YourName\Desktop\student_planner
```

### Step 3: Run the Application
```bash
python app.py
```

### Step 4: Open Browser
1. Open Google Chrome
2. Type in address bar: `localhost:5000`
3. Press Enter
4. You should see the login page!

---

## ✅ First Time Usage

### Create an Account:
1. Click "Register here" on login page
2. Enter any username, email, password
3. Click "Register"

### Login:
1. Enter your username and password
2. Click "Login"
3. You'll see the dashboard!

---

## 📊 Test the Application

### 1. Add a Subject
- Click "Subjects" in navbar
- Click "Add Subject"
- Fill in: Subject Name (e.g., "Data Structures"), Code (e.g., "CS101"), Credits (e.g., "4")
- Click "Add Subject"

### 2. Create Timetable
- Click "Timetable" in navbar
- Click "Add Schedule"
- Select subject, day (e.g., Monday), time (e.g., 9:00 AM - 11:00 AM)
- Add topic (optional)
- Click "Add to Timetable"

### 3. Add a Task
- Click "Tasks" in navbar
- Click "Add Task"
- Select subject, enter task name (e.g., "Assignment 1")
- Select type (e.g., "Assignment")
- Set deadline
- Click "Add Task"

### 4. Mark Task Complete
- Go to Tasks page
- Click "✓ Complete" on any pending task
- See it move to completed section!

### 5. Check Progress
- Click "Progress" in navbar
- See your completion percentage
- View subject-wise progress bars

---

## 🛑 How to Stop the Server

Press `Ctrl + C` in the Command Prompt/Terminal where the server is running.

---

## 🔄 How to Restart

Just run `python app.py` again!

---

## ⚠️ Troubleshooting

### Problem: "Python is not recognized"
**Solution:** Python is not installed or not in PATH.
- Reinstall Python
- During installation, check "Add Python to PATH"

### Problem: "Flask not found"
**Solution:** Run `pip install flask`

### Problem: "Port 5000 is in use"
**Solution:** 
1. Close any other programs using port 5000
2. OR change the port in app.py (last line):
   ```python
   app.run(debug=True, port=5001)
   ```
   Then access: `localhost:5001`

### Problem: Page won't load
**Solution:**
1. Make sure Flask server is running (you should see messages in terminal)
2. Check if you typed the correct URL: `localhost:5000`
3. Try `127.0.0.1:5000` instead

### Problem: "Template not found"
**Solution:**
1. Make sure you're running `python app.py` from the `student_planner` folder
2. Check that `templates` folder exists with all HTML files

### Problem: Styles not showing
**Solution:**
1. Hard refresh browser: `Ctrl + Shift + R`
2. Clear browser cache
3. Check that `static/style.css` exists

---

## 📁 Required Folder Structure

Make sure your folder looks like this:
```
student_planner/
├── app.py
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── subjects.html
│   ├── add_subject.html
│   ├── timetable.html
│   ├── add_timetable.html
│   ├── tasks.html
│   ├── add_task.html
│   └── progress.html
└── static/
    └── style.css
```

---

## 🗑️ How to Reset Everything

If you want to start fresh (delete all data):
1. Stop the server (Ctrl + C)
2. Delete the file `study_planner.db`
3. Restart the server (`python app.py`)
4. Database will be recreated empty
5. You'll need to register again

---

## 💾 How to Backup Your Data

Your data is in `study_planner.db` file.
To backup:
1. Stop the server
2. Copy `study_planner.db` to a safe location
3. To restore, just copy it back

---

## 🎯 Demo Flow for Presentation

1. **Start the application**
   - Run `python app.py`
   - Open `localhost:5000`

2. **Show registration**
   - Register a new user
   - Show it redirects to login

3. **Login and dashboard**
   - Login with credentials
   - Show dashboard with 0 statistics

4. **Add 2-3 subjects**
   - Show how subjects are listed
   - Point out subject cards

5. **Create timetable entries**
   - Add entries for different days
   - Show weekly view

6. **Add multiple tasks**
   - Add different types (Assignment, Exam, Project)
   - Show pending tasks list

7. **Complete some tasks**
   - Click complete button
   - Show how they move to completed

8. **Show progress tracking**
   - Display overall percentage
   - Show subject-wise progress bars

9. **Logout and login again**
   - Show session management
   - Show data persists

---

## 📞 Need Help?

- Read `README.md` for detailed instructions
- Read `PROJECT_EXPLANATION.md` for how it works
- Check code comments in `app.py`

**Remember:** This is a learning project. It's okay if things go wrong during demo - just restart!

---

## ✨ Pro Tips

1. **Before Presentation:**
   - Test run the application
   - Create some sample data
   - Practice the demo flow

2. **During Presentation:**
   - Keep browser and terminal visible
   - Explain what you're clicking
   - Show the database file in folder

3. **For Viva:**
   - Be ready to show any file
   - Explain any function if asked
   - Know how data flows

**You've got this! 🎓**
