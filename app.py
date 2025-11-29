from flask import Flask, render_template, request, redirect
from werkzeug.security import generate_password_hash
import sqlite3
app = Flask(__name__)

db_name= 'basadannix.db'

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = generate_password_hash(request.form['password'])
        
        con = sqlite3.connect(db_name)
        cur= con.cursor()
        cur.execute('INSERT INTO users(username, password_hash, role), VALUES(?,?,?,?)', (username, password, 'tourist' ))
        con.commit()
        con.close()
    else:
        return render_template('register.html')

    

app.run(debug=True, host='0.0.0.0', port=5001)
