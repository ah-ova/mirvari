import sqlite3
import os
from werkzeug.security import generate_password_hash

db_name = 'basadannix.db'

def init_db():
    if os.path.exists(db_name):
        return
    
    con = sqlite3.connect(db_name)
    cur= con.cursor()
    
    cur.execute('''
    CREATE TABLE users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        role TEXT DEFAULT 'tourist',
    )
''')
    con.commit()
    con.close()