# STUDENT STUDY PLANNER - COMPLETE PROJECT EXPLANATION

## 📚 TABLE OF CONTENTS
1. Project Architecture
2. How Each Module Works
3. Code Flow Explanation
4. Database Operations
5. Session Management
6. Common Viva Questions & Answers

---

## 1. PROJECT ARCHITECTURE

### Frontend (What User Sees)
- **HTML Templates**: 11 different pages for various functions
- **CSS Styling**: Single stylesheet for consistent design
- **Navigation**: Common navbar across all pages (using template inheritance)

### Backend (How It Works)
- **Flask Framework**: Handles routing and request processing
- **SQLite Database**: Stores all user data
- **Session Management**: Keeps users logged in

### Data Flow
```
User → Browser → Flask Routes → Database → Flask → HTML Template → User
```

---

## 2. HOW EACH MODULE WORKS

### Module 1: User Registration & Login

**Registration Process:**
1. User fills form with username, email, password
2. Form data sent to `/register` route via POST method
3. Flask receives data using `request.form['username']`
4. Data inserted into `users` table
5. If username exists, SQLite raises IntegrityError
6. Success: Redirect to login, Error: Show flash message

**Login Process:**
1. User enters username and password
2. Flask queries database: `SELECT * FROM users WHERE username=? AND password=?`
3. If match found, user data stored in session
4. Session stores: `session['user_id']` and `session['username']`
5. Redirect to dashboard

**Logout Process:**
1. User clicks logout
2. `session.clear()` removes all session data
3. Redirect to login page

### Module 2: Subject Management

**How Adding Subject Works:**
1. User fills form (subject name, code, credits)
2. POST request to `/subjects/add`
3. Flask executes SQL INSERT:
   ```sql
   INSERT INTO subjects (user_id, subject_name, subject_code, credits) 
   VALUES (?, ?, ?, ?)
   ```
4. `user_id` from session ensures subjects belong to logged-in user
5. Redirect to subjects list

**Viewing Subjects:**
1. GET request to `/subjects`
2. Flask queries: `SELECT * FROM subjects WHERE user_id = ?`
3. Results passed to template as `subjects` variable
4. Template loops through subjects using Jinja2:
   ```html
   {% for subject in subjects %}
       {{ subject.subject_name }}
   {% endfor %}
   ```

### Module 3: Study Timetable

**How Timetable Works:**
1. User selects: subject, day, start time, end time, topic
2. Data inserted into `timetable` table with user_id and subject_id
3. When viewing timetable:
   - JOIN query fetches subject names
   - Entries organized by day (Monday to Sunday)
   - Sorted by start time
4. Template displays in day-wise sections

**SQL Query for Timetable:**
```sql
SELECT t.*, s.subject_name 
FROM timetable t
JOIN subjects s ON t.subject_id = s.id
WHERE t.user_id = ?
ORDER BY day_of_week, start_time
```

### Module 4: Task & Exam Management

**Adding Tasks:**
1. User fills: subject, task name, type, deadline
2. Task created with status = 'pending'
3. Stored with user_id and subject_id (foreign keys)

**Task Completion:**
1. User clicks "Complete" button
2. Link: `/tasks/complete/<task_id>`
3. Flask updates: `UPDATE tasks SET status='completed' WHERE id=?`
4. Page refreshes showing updated lists

**Viewing Tasks:**
- Separate lists for pending and completed
- Each task shows: name, type, subject, deadline
- Type shown as colored badge (Assignment, Exam, etc.)

### Module 5: Progress Tracking

**How Progress is Calculated:**

1. **Overall Progress:**
```python
total_tasks = COUNT all tasks for user
completed_tasks = COUNT tasks WHERE status='completed'
percentage = (completed_tasks / total_tasks) × 100
```

2. **Subject-wise Progress:**
```sql
SELECT 
    subject_name,
    COUNT(tasks) as total,
    SUM(status='completed') as completed
FROM subjects 
JOIN tasks
GROUP BY subject_id
```

3. **Progress Bar:**
- CSS width property set to percentage
- Color gradient based on completion
- Animated transition when value changes

---

## 3. CODE FLOW EXPLANATION

### Example: How Adding a Task Works (Step-by-Step)

**Step 1: User Clicks "Add Task"**
```python
@app.route('/tasks/add', methods=['GET'])
def add_task():
    # Check if logged in
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    # Get subjects for dropdown
    subjects = fetch_from_database()
    
    # Render form with subjects
    return render_template('add_task.html', subjects=subjects)
```

**Step 2: User Fills Form and Submits**
- Browser sends POST request with form data
- Data format: `{'subject_id': '1', 'task_name': 'Assignment 1', ...}`

**Step 3: Flask Processes POST Request**
```python
@app.route('/tasks/add', methods=['POST'])
def add_task():
    # Get form data
    subject_id = request.form['subject_id']
    task_name = request.form['task_name']
    task_type = request.form['task_type']
    deadline = request.form['deadline']
    
    # Connect to database
    conn = sqlite3.connect('study_planner.db')
    
    # Insert into database
    conn.execute(
        'INSERT INTO tasks (user_id, subject_id, task_name, task_type, deadline) 
         VALUES (?, ?, ?, ?, ?)',
        (session['user_id'], subject_id, task_name, task_type, deadline)
    )
    
    # Save changes
    conn.commit()
    conn.close()
    
    # Show success message
    flash('Task added successfully!', 'success')
    
    # Redirect to tasks page
    return redirect(url_for('tasks'))
```

**Step 4: Display Tasks**
```python
@app.route('/tasks')
def tasks():
    # Fetch all tasks with JOIN to get subject names
    all_tasks = execute_query('''
        SELECT t.*, s.subject_name 
        FROM tasks t
        JOIN subjects s ON t.subject_id = s.id
        WHERE t.user_id = ?
    ''', (session['user_id'],))
    
    # Separate by status
    pending = [t for t in all_tasks if t['status'] == 'pending']
    completed = [t for t in all_tasks if t['status'] == 'completed']
    
    return render_template('tasks.html', 
                          pending_tasks=pending, 
                          completed_tasks=completed)
```

---

## 4. DATABASE OPERATIONS

### How SQLite Works in This Project

**Creating Connection:**
```python
conn = sqlite3.connect('study_planner.db')
conn.row_factory = sqlite3.Row  # Allows column access by name
cursor = conn.cursor()
```

**Inserting Data:**
```python
cursor.execute(
    'INSERT INTO subjects (user_id, subject_name) VALUES (?, ?)',
    (user_id, subject_name)  # ? prevents SQL injection
)
conn.commit()  # MUST commit to save changes
```

**Fetching Data:**
```python
cursor.execute('SELECT * FROM subjects WHERE user_id = ?', (user_id,))
results = cursor.fetchall()  # Returns list of rows
```

**Updating Data:**
```python
cursor.execute(
    'UPDATE tasks SET status = ? WHERE id = ?',
    ('completed', task_id)
)
conn.commit()
```

**Always Close Connection:**
```python
conn.close()
```

### Why Foreign Keys?
```sql
FOREIGN KEY (user_id) REFERENCES users(id)
```
- Ensures data integrity
- Links subjects/tasks to specific users
- Prevents orphaned records

---

## 5. SESSION MANAGEMENT

### What is a Session?
- Temporary storage for user data
- Stored on server, not in database
- Expires when browser closes or user logs out

### How Sessions Work Here:
```python
# Login - Store data
session['user_id'] = 123
session['username'] = 'john'

# Check if logged in
if 'user_id' not in session:
    redirect(url_for('login'))

# Access session data
current_user = session['user_id']

# Logout - Clear session
session.clear()
```

### Why Use Sessions?
1. No need to pass user_id in every URL
2. Secure - can't be modified by user
3. Automatic - Flask handles everything

---

## 6. COMMON VIVA QUESTIONS & ANSWERS

### Q1: What is Flask and why did you use it?
**Answer:** Flask is a lightweight Python web framework. I used it because:
- Easy to learn and implement
- Built-in development server
- Template engine (Jinja2) included
- Perfect for small to medium projects
- Good for college-level projects

### Q2: What is the difference between GET and POST methods?
**Answer:**
- **GET**: Used to retrieve/view data (e.g., viewing subjects list)
  - Data visible in URL
  - Can be bookmarked
  - Used for search, pagination
  
- **POST**: Used to send/modify data (e.g., adding a task)
  - Data hidden in request body
  - More secure
  - Used for forms, login, registration

### Q3: How does the login system work?
**Answer:**
1. User enters username and password
2. We query database to check if username and password match
3. If match found, we store user_id in session
4. Session keeps user logged in across pages
5. Before showing any page, we check if user_id exists in session
6. If not logged in, redirect to login page

### Q4: What is SQLite and why use it?
**Answer:**
- SQLite is a lightweight, file-based database
- Advantages:
  - No separate server needed
  - Single file storage (study_planner.db)
  - Perfect for small applications
  - Built into Python (no installation)
  - Easy to backup (just copy the .db file)

### Q5: How do you prevent SQL injection?
**Answer:** By using parameterized queries with placeholders (?):
```python
# WRONG (Vulnerable):
query = "SELECT * FROM users WHERE username='" + username + "'"

# CORRECT (Safe):
cursor.execute('SELECT * FROM users WHERE username=?', (username,))
```
The ? placeholder safely escapes special characters.

### Q6: How is progress percentage calculated?
**Answer:**
```python
total_tasks = Total number of tasks for the user
completed_tasks = Number of tasks with status='completed'
percentage = (completed_tasks / total_tasks) × 100

# Example:
# Total: 10 tasks
# Completed: 7 tasks
# Progress: (7/10) × 100 = 70%
```

### Q7: What is template inheritance in Flask?
**Answer:** Template inheritance allows reusing HTML code:
- `base.html` contains common elements (navbar, footer)
- Other templates extend base.html
- Syntax: `{% extends "base.html" %}`
- Add unique content in `{% block content %}...{% endblock %}`
- Reduces code duplication

### Q8: How do foreign keys work in your database?
**Answer:**
```sql
subject_id INTEGER,
FOREIGN KEY (subject_id) REFERENCES subjects(id)
```
- Links tasks to subjects
- Ensures subject exists before creating task
- If subject deleted, can cascade delete tasks
- Maintains data consistency

### Q9: What happens when you run app.py?
**Answer:**
1. Flask application initialized
2. Database checked/created (init_db())
3. All routes registered (@app.route)
4. Development server starts on port 5000
5. Listens for HTTP requests
6. When request comes, matches URL to route
7. Executes corresponding function
8. Returns HTML response

### Q10: How would you deploy this for real use?
**Answer:** For production:
1. Change debug=False
2. Use stronger secret key
3. Hash passwords (use bcrypt or werkzeug)
4. Use production database (PostgreSQL/MySQL)
5. Deploy on cloud (Heroku, AWS, PythonAnywhere)
6. Add HTTPS
7. Implement proper error handling
8. Add input validation

### Q11: What is the purpose of flash messages?
**Answer:**
- Show temporary notifications to users
- Example: "Task added successfully!"
- Stored in session, displayed once
- Automatically cleared after showing
- Used for success/error/info messages

### Q12: How does the timetable organize by days?
**Answer:**
1. Fetch all timetable entries from database
2. Create dictionary with days as keys
3. Loop through entries and group by day_of_week
4. Use CASE statement in SQL for proper ordering (Monday=1, Tuesday=2, etc.)
5. Template loops through days and displays entries

---

## 🎯 QUICK SUMMARY FOR VIVA

**Core Technologies:**
- Python 3, Flask framework, SQLite database, HTML/CSS

**Main Features:**
1. User authentication (register/login)
2. CRUD operations (Create, Read, Update, Delete)
3. Session-based user tracking
4. Database relationships (foreign keys)
5. Progress calculation and visualization

**Key Concepts:**
- MVC Pattern (Model-View-Controller)
- Template inheritance
- Form handling (GET/POST)
- Database queries (SQL)
- Session management
- Responsive design (CSS)

**Why This Stack:**
- Simple and educational
- No complex setup required
- Easy to understand and explain
- Good for learning web development basics
- Can run on any system with Python

---

## 💡 TIPS FOR VIVA

1. **Understand the flow**: Know how data moves from form → Flask → Database → Template
2. **Know your code**: Be able to explain any function
3. **Practice running**: Demo the application smoothly
4. **Prepare answers**: Review these Q&A before viva
5. **Be honest**: If you don't know something, say so
6. **Show enthusiasm**: Explain what you learned

**Good luck with your presentation! 🎓**
