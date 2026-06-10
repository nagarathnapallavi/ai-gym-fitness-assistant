import sqlite3
from datetime import datetime

DB_NAME = "gym_assistant.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # 1. Users Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            role TEXT DEFAULT 'user'
        )
    ''')
    
    # 2. Daily Logs Table (Water, Exercises)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS daily_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            date TEXT NOT NULL,
            water_ml INTEGER DEFAULT 0,
            workout_count INTEGER DEFAULT 0,
            FOREIGN KEY(username) REFERENCES users(username)
        )
    ''')
    
    # Insert a default administrator account for the admin dashboard requirement
    try:
        cursor.execute("INSERT INTO users (username, role) VALUES ('admin', 'admin')")
    except sqlite3.IntegrityError:
        pass # Admin already exists
        
    conn.commit()
    conn.close()

def log_water(username, ml):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    today = datetime.now().strftime("%Y-%m-%d")
    
    # Check if a log exists for today
    cursor.execute("SELECT id, water_ml FROM daily_logs WHERE username=? AND date=?", (username, today))
    row = cursor.fetchone()
    
    if row:
        new_water = row[1] + ml
        cursor.execute("UPDATE daily_logs SET water_ml=? WHERE id=?", (new_water, row[0]))
    else:
        cursor.execute("INSERT INTO daily_logs (username, date, water_ml, workout_count) VALUES (?, ?, ?, 0)", (username, today, ml))
        
    conn.commit()
    conn.close()

def get_today_water(username):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    today = datetime.now().strftime("%Y-%m-%d")
    cursor.execute("SELECT water_ml FROM daily_logs WHERE username=? AND date=?", (username, today))
    row = cursor.fetchone()
    conn.close()
    return row[0] if row else 0

def get_admin_analytics():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM users WHERE role='user'")
    total_users = cursor.fetchone()[0]
    
    cursor.execute("SELECT SUM(water_ml) FROM daily_logs")
    total_water = cursor.fetchone()[0] or 0
    conn.close()
    return total_users, total_water

# Initialize the database immediately when imported
init_db()