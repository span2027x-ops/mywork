import sqlite3, pandas as pd
DB_NAME="tasks.db"

def init_db():
    conn=sqlite3.connect(DB_NAME)
    c=conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS tasks(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT, description TEXT, due_date TEXT,
        urgency INTEGER, importance INTEGER, quadrant TEXT, status TEXT)""")
    conn.commit(); conn.close()

def add_task(title, description, due_date, urgency, importance, quadrant, status):
    conn=sqlite3.connect(DB_NAME); c=conn.cursor()
    c.execute("INSERT INTO tasks(title,description,due_date,urgency,importance,quadrant,status) VALUES(?,?,?,?,?,?,?)",
              (title,description,due_date,urgency,importance,quadrant,status))
    conn.commit(); conn.close()

def get_tasks():
    conn=sqlite3.connect(DB_NAME)
    df=pd.read_sql_query("SELECT * FROM tasks", conn)
    conn.close()
    return df