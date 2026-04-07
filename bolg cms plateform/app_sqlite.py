"""
Nexus CMS - SQLite Version (No SQL Server Required)
Run this to use SQLite instead of MSSQL
"""

import sqlite3
import os
from flask import Flask, render_template, request, redirect, url_for, g, session, flash
from werkzeug.utils import secure_filename
import datetime

app = Flask(__name__)
app.secret_key = 'super_secret_key_change_in_production'

# --- IMAGE UPLOAD CONFIG ---
UPLOAD_FOLDER = os.path.join('static', 'uploads')
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# --- DATABASE CONFIGURATION ---
DATABASE = 'blog.db'

def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
        db.row_factory = sqlite3.Row
    return db

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

def init_db():
    with app.app_context():
        db = get_db()
        cursor = db.cursor()
        
        # Create posts table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS posts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT NOT NULL,
                image_path TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Create admins table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS admins (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL
            )
        ''')
        
        # Insert default admin
        cursor.execute('''
            INSERT OR IGNORE INTO admins (username, password) VALUES ('kushal', '1213')
        ''')
        
        # Create writers table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS writers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL
            )
        ''')
        
        db.commit()
        print("✅ Database initialized successfully!")

@app.route('/')
def index():
    db = get_db()
    cursor = db.cursor()
    cursor.execute('SELECT * FROM posts ORDER BY created_at DESC')
    posts = cursor.fetchall()
    return render_template('index.html', posts=posts)

@app.route('/post/<int:post_id>')
def post(post_id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute('SELECT * FROM posts WHERE id = ?', (post_id,))
    post = cursor.fetchone()
    if post is None:
        return "Post not found", 404
    return render_template('post.html', post=post)

@app.route('/login/admin', methods=['GET', 'POST'])
def login_admin():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        db = get_db()
        cursor = db.cursor()
        cursor.execute('SELECT * FROM admins WHERE username = ? AND password = ?', (username, password))
        user = cursor.fetchone()
        
        if user:
            session['user_id'] = user['id']
            session['role'] = 'admin'
            session['username'] = user['username']
            return redirect(url_for('admin'))
        else:
            flash("Invalid admin credentials!")
            
    return render_template('login_admin.html')

@app.route('/login/writer', methods=['GET', 'POST'])
def login_writer():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        db = get_db()
        cursor = db.cursor()
        cursor.execute('SELECT * FROM writers WHERE username = ? AND password = ?', (username, password))
        user = cursor.fetchone()
        
        if user:
            session['user_id'] = user['id']
            session['role'] = 'writer'
            session['username'] = user['username']
            return redirect(url_for('writer'))
        else:
            flash("Invalid content writer credentials!")
            
    return render_template('login_writer.html')

@app.route('/register/writer', methods=['GET', 'POST'])
def register_writer():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        db = get_db()
        cursor = db.cursor()
        
        # Check if username exists
        cursor.execute('SELECT * FROM writers WHERE username = ?', (username,))
        existing_user = cursor.fetchone()
        
        if existing_user:
            flash("Username already exists! Please choose a different one.")
            return redirect(url_for('register_writer'))
            
        # Insert new writer
        cursor.execute("INSERT INTO writers (username, password) VALUES (?, ?)", (username, password))
        db.commit()
        
        flash("Registration successful! You can now log in.")
        return redirect(url_for('login_writer'))
        
    return render_template('register_writer.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

@app.route('/admin', methods=['GET'])
def admin():
    if session.get('role') != 'admin':
        return redirect(url_for('login_admin'))
    db = get_db()
    cursor = db.cursor()
    cursor.execute('SELECT * FROM posts ORDER BY created_at DESC')
    posts = cursor.fetchall()
    return render_template('admin.html', posts=posts)

@app.route('/writer', methods=['GET'])
def writer():
    if session.get('role') != 'writer':
        return redirect(url_for('login_writer'))
    db = get_db()
    cursor = db.cursor()
    cursor.execute('SELECT * FROM posts ORDER BY created_at DESC')
    posts = cursor.fetchall()
    return render_template('writer.html', posts=posts)

@app.route('/add_post', methods=['POST'])
def add_post():
    if session.get('role') not in ['admin', 'writer']:
        return redirect(url_for('index'))
        
    title = request.form.get('title')
    content = request.form.get('content')
    image = request.files.get('image')
    image_path = None
    
    if image and image.filename != '':
        filename = secure_filename(image.filename)
        path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        image.save(path)
        image_path = f"uploads/{filename}"
        
    if title and content:
        db = get_db()
        cursor = db.cursor()
        if image_path:
            cursor.execute('INSERT INTO posts (title, content, image_path) VALUES (?, ?, ?)', 
                         (title, content, image_path))
        else:
            cursor.execute('INSERT INTO posts (title, content) VALUES (?, ?)', 
                         (title, content))
        db.commit()
        
    if session.get('role') == 'admin':
        return redirect(url_for('admin'))
    else:
        return redirect(url_for('writer'))

@app.route('/admin/delete/<int:post_id>', methods=['POST'])
def delete_post(post_id):
    if session.get('role') != 'admin':
        return "Unauthorized", 403
    db = get_db()
    cursor = db.cursor()
    cursor.execute('DELETE FROM posts WHERE id = ?', (post_id,))
    db.commit()
    return redirect(url_for('admin'))

if __name__ == '__main__':
    init_db()
    print("🚀 Starting Nexus CMS on http://127.0.0.1:5000")
    print("📊 Admin Login: kushal / 1213")
    app.run(debug=True, port=5000)
