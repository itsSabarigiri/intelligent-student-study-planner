# Student Study Planner - Flask Backend
# This is the main application file that handles all routes and database operations

from flask import Flask, render_template, request, redirect, url_for, session, flash
import sqlite3
from datetime import datetime
import os

# Initialize Flask application
app = Flask(__name__)
app.secret_key = 'your_secret_key_12345'  # Required for session management

# Database file path
DATABASE = 'study_planner.db'

# ========== DATABASE FUNCTIONS ==========

def get_db_connection():
    """Create and return a database connection"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row  # Allows accessing columns by name
    return conn

def init_db():
    """Initialize the database with all required tables"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Create Users table for registration and login
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            email TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create Subjects table to store user's subjects
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS subjects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            subject_name TEXT NOT NULL,
            subject_code TEXT,
            credits INTEGER,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    ''')
    
    # Create Timetable table for daily/weekly study schedule
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS timetable (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            subject_id INTEGER NOT NULL,
            day_of_week TEXT NOT NULL,
            start_time TEXT NOT NULL,
            end_time TEXT NOT NULL,
            topic TEXT,
            FOREIGN KEY (user_id) REFERENCES users(id),
            FOREIGN KEY (subject_id) REFERENCES subjects(id)
        )
    ''')
    
    # Create Tasks table for assignments and deadlines
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            subject_id INTEGER NOT NULL,
            task_name TEXT NOT NULL,
            task_type TEXT NOT NULL,
            deadline DATE NOT NULL,
            status TEXT DEFAULT 'pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id),
            FOREIGN KEY (subject_id) REFERENCES subjects(id)
        )
    ''')
    
    conn.commit()
    conn.close()
    print("Database initialized successfully!")

# Initialize database when app starts
init_db()

# ========== AUTHENTICATION ROUTES ==========

@app.route('/')
def index():
    """Home page - redirects to login if not authenticated"""
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration page"""
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        email = request.form['email']
        
        conn = get_db_connection()
        try:
            # Insert new user into database
            conn.execute('INSERT INTO users (username, password, email) VALUES (?, ?, ?)',
                        (username, password, email))
            conn.commit()
            flash('Registration successful! Please login.', 'success')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash('Username already exists!', 'error')
        finally:
            conn.close()
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login page"""
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        conn = get_db_connection()
        user = conn.execute('SELECT * FROM users WHERE username = ? AND password = ?',
                           (username, password)).fetchone()
        conn.close()
        
        if user:
            # Store user info in session
            session['user_id'] = user['id']
            session['username'] = user['username']
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password!', 'error')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    """Logout user and clear session"""
    session.clear()
    flash('Logged out successfully!', 'success')
    return redirect(url_for('login'))

# ========== DASHBOARD ROUTE ==========

@app.route('/dashboard')
def dashboard():
    """Main dashboard showing overview of all modules"""
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    user_id = session['user_id']
    conn = get_db_connection()
    
    # Get counts for dashboard cards
    subject_count = conn.execute('SELECT COUNT(*) as count FROM subjects WHERE user_id = ?',
                                 (user_id,)).fetchone()['count']
    
    task_count = conn.execute('SELECT COUNT(*) as count FROM tasks WHERE user_id = ? AND status = "pending"',
                             (user_id,)).fetchone()['count']
    
    timetable_count = conn.execute('SELECT COUNT(*) as count FROM timetable WHERE user_id = ?',
                                   (user_id,)).fetchone()['count']
    
    # Calculate progress percentage
    total_tasks = conn.execute('SELECT COUNT(*) as count FROM tasks WHERE user_id = ?',
                              (user_id,)).fetchone()['count']
    completed_tasks = conn.execute('SELECT COUNT(*) as count FROM tasks WHERE user_id = ? AND status = "completed"',
                                   (user_id,)).fetchone()['count']
    
    progress_percentage = (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0
    
    conn.close()
    
    return render_template('dashboard.html',
                         subject_count=subject_count,
                         task_count=task_count,
                         timetable_count=timetable_count,
                         progress_percentage=round(progress_percentage, 1),
                         total_tasks=total_tasks,
                         completed_tasks=completed_tasks)

# ========== SUBJECT MANAGEMENT ROUTES ==========

@app.route('/subjects')
def subjects():
    """View all subjects"""
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    conn = get_db_connection()
    subjects = conn.execute('SELECT * FROM subjects WHERE user_id = ? ORDER BY created_at DESC',
                           (session['user_id'],)).fetchall()
    conn.close()
    
    return render_template('subjects.html', subjects=subjects)

@app.route('/subjects/add', methods=['GET', 'POST'])
def add_subject():
    """Add a new subject"""
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        subject_name = request.form['subject_name']
        subject_code = request.form['subject_code']
        credits = request.form['credits']
        
        conn = get_db_connection()
        conn.execute('INSERT INTO subjects (user_id, subject_name, subject_code, credits) VALUES (?, ?, ?, ?)',
                    (session['user_id'], subject_name, subject_code, credits))
        conn.commit()
        conn.close()
        
        flash('Subject added successfully!', 'success')
        return redirect(url_for('subjects'))
    
    return render_template('add_subject.html')

# ========== TIMETABLE ROUTES ==========

@app.route('/timetable')
def timetable():
    """View weekly timetable"""
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    conn = get_db_connection()
    
    # Get all timetable entries with subject names
    timetable_entries = conn.execute('''
        SELECT t.*, s.subject_name 
        FROM timetable t
        JOIN subjects s ON t.subject_id = s.id
        WHERE t.user_id = ?
        ORDER BY 
            CASE t.day_of_week
                WHEN 'Monday' THEN 1
                WHEN 'Tuesday' THEN 2
                WHEN 'Wednesday' THEN 3
                WHEN 'Thursday' THEN 4
                WHEN 'Friday' THEN 5
                WHEN 'Saturday' THEN 6
                WHEN 'Sunday' THEN 7
            END,
            t.start_time
    ''', (session['user_id'],)).fetchall()
    
    conn.close()
    
    # Organize entries by day
    days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    timetable_by_day = {day: [] for day in days}
    
    for entry in timetable_entries:
        timetable_by_day[entry['day_of_week']].append(entry)
    
    return render_template('timetable.html', timetable_by_day=timetable_by_day, days=days)

@app.route('/timetable/add', methods=['GET', 'POST'])
def add_timetable():
    """Add a new timetable entry"""
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        subject_id = request.form['subject_id']
        day_of_week = request.form['day_of_week']
        start_time = request.form['start_time']
        end_time = request.form['end_time']
        topic = request.form['topic']
        
        conn = get_db_connection()
        conn.execute('''INSERT INTO timetable (user_id, subject_id, day_of_week, start_time, end_time, topic)
                       VALUES (?, ?, ?, ?, ?, ?)''',
                    (session['user_id'], subject_id, day_of_week, start_time, end_time, topic))
        conn.commit()
        conn.close()
        
        flash('Timetable entry added successfully!', 'success')
        return redirect(url_for('timetable'))
    
    # Get subjects for dropdown
    conn = get_db_connection()
    subjects = conn.execute('SELECT * FROM subjects WHERE user_id = ?', (session['user_id'],)).fetchall()
    conn.close()
    
    return render_template('add_timetable.html', subjects=subjects)

# ========== TASK MANAGEMENT ROUTES ==========

@app.route('/tasks')
def tasks():
    """View all tasks and exams"""
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    conn = get_db_connection()
    
    # Get all tasks with subject names
    all_tasks = conn.execute('''
        SELECT t.*, s.subject_name 
        FROM tasks t
        JOIN subjects s ON t.subject_id = s.id
        WHERE t.user_id = ?
        ORDER BY t.deadline ASC, t.created_at DESC
    ''', (session['user_id'],)).fetchall()
    
    conn.close()
    
    # Separate tasks by status
    pending_tasks = [task for task in all_tasks if task['status'] == 'pending']
    completed_tasks = [task for task in all_tasks if task['status'] == 'completed']
    
    return render_template('tasks.html', pending_tasks=pending_tasks, completed_tasks=completed_tasks)

@app.route('/tasks/add', methods=['GET', 'POST'])
def add_task():
    """Add a new task or exam"""
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        subject_id = request.form['subject_id']
        task_name = request.form['task_name']
        task_type = request.form['task_type']
        deadline = request.form['deadline']
        
        conn = get_db_connection()
        conn.execute('''INSERT INTO tasks (user_id, subject_id, task_name, task_type, deadline)
                       VALUES (?, ?, ?, ?, ?)''',
                    (session['user_id'], subject_id, task_name, task_type, deadline))
        conn.commit()
        conn.close()
        
        flash('Task added successfully!', 'success')
        return redirect(url_for('tasks'))
    
    # Get subjects for dropdown
    conn = get_db_connection()
    subjects = conn.execute('SELECT * FROM subjects WHERE user_id = ?', (session['user_id'],)).fetchall()
    conn.close()
    
    return render_template('add_task.html', subjects=subjects)

@app.route('/tasks/complete/<int:task_id>')
def complete_task(task_id):
    """Mark a task as completed"""
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    conn = get_db_connection()
    conn.execute('UPDATE tasks SET status = "completed" WHERE id = ? AND user_id = ?',
                (task_id, session['user_id']))
    conn.commit()
    conn.close()
    
    flash('Task marked as completed!', 'success')
    return redirect(url_for('tasks'))

@app.route('/tasks/pending/<int:task_id>')
def pending_task(task_id):
    """Mark a task as pending again"""
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    conn = get_db_connection()
    conn.execute('UPDATE tasks SET status = "pending" WHERE id = ? AND user_id = ?',
                (task_id, session['user_id']))
    conn.commit()
    conn.close()
    
    flash('Task marked as pending!', 'success')
    return redirect(url_for('tasks'))

# ========== PROGRESS TRACKING ROUTE ==========

@app.route('/progress')
def progress():
    """View progress tracking with statistics"""
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    conn = get_db_connection()
    
    # Get overall statistics
    total_tasks = conn.execute('SELECT COUNT(*) as count FROM tasks WHERE user_id = ?',
                              (session['user_id'],)).fetchone()['count']
    
    completed_tasks = conn.execute('SELECT COUNT(*) as count FROM tasks WHERE user_id = ? AND status = "completed"',
                                   (session['user_id'],)).fetchone()['count']
    
    pending_tasks = total_tasks - completed_tasks
    
    # Calculate percentage
    completion_percentage = (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0
    
    # Get subject-wise progress
    subject_progress = conn.execute('''
        SELECT 
            s.subject_name,
            COUNT(t.id) as total,
            SUM(CASE WHEN t.status = 'completed' THEN 1 ELSE 0 END) as completed
        FROM subjects s
        LEFT JOIN tasks t ON s.id = t.subject_id AND t.user_id = ?
        WHERE s.user_id = ?
        GROUP BY s.id, s.subject_name
        HAVING total > 0
    ''', (session['user_id'], session['user_id'])).fetchall()
    
    conn.close()
    
    return render_template('progress.html',
                         total_tasks=total_tasks,
                         completed_tasks=completed_tasks,
                         pending_tasks=pending_tasks,
                         completion_percentage=round(completion_percentage, 1),
                         subject_progress=subject_progress)

# ========== RUN APPLICATION ==========

if __name__ == '__main__':
    app.run(debug=True, port=5000)
