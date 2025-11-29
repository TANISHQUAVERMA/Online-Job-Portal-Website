import sqlite3
import os
import pandas as pd   # needed for get_jobs()


# --- FUNCTION TO GET DATABASE PATH ---
def get_db_connection():
    # Create 'data' folder if not exists
    if not os.path.exists("data"):
        os.makedirs("data")

    # Absolute path to DB file
    db_path = os.path.abspath("data/job_portal.db")
    return sqlite3.connect(db_path)


# --- CREATE TABLES ---
def create_tables():
    conn = get_db_connection()
    c = conn.cursor()

    c.execute('''CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT,
                    email TEXT UNIQUE,
                    password TEXT,
                    role TEXT
                )''')

    c.execute('''CREATE TABLE IF NOT EXISTS jobs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT,
                    company TEXT,
                    skills TEXT,
                    description TEXT
                )''')

    conn.commit()
    conn.close()


# --- ADD USER ---
def add_user(name, email, password, role):
    conn = get_db_connection()
    c = conn.cursor()
    c.execute("INSERT INTO users (name, email, password, role) VALUES (?, ?, ?, ?)",
              (name, email, password, role))
    conn.commit()
    conn.close()


# --- ADD JOB ---
def add_job(title, company, skills, description):
    conn = get_db_connection()
    c = conn.cursor()
    c.execute("INSERT INTO jobs (title, company, skills, description) VALUES (?, ?, ?, ?)",
              (title, company, skills, description))
    conn.commit()
    conn.close()


# --- GET ALL JOBS ---
def get_jobs():
    conn = get_db_connection()
    df = pd.read_sql_query("SELECT * FROM jobs", conn)
    conn.close()
    return df


# --- USER LOGIN VALIDATION ---
def validate_user(email, password):
    conn = get_db_connection()
    c = conn.cursor()
    c.execute("SELECT * FROM users WHERE email=? AND password=?", (email, password))
    data = c.fetchone()
    conn.close()
    return data
