from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Create database
def init_db():
    conn = sqlite3.connect('waste.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS waste_reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            location TEXT,
            waste_type TEXT
        )
    ''')
    conn.commit()
    conn.close()

init_db()

# Home page
@app.route('/')
def home():
    return render_template('index.html')

# Submit form
@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    location = request.form['location']
    waste_type = request.form['waste_type']

    conn = sqlite3.connect('waste.db')
    c = conn.cursor()
    c.execute("INSERT INTO waste_reports (name, location, waste_type) VALUES (?, ?, ?)",
              (name, location, waste_type))
    conn.commit()
    conn.close()

    return redirect('/reports')

# Show reports
@app.route('/reports')
def reports():
    conn = sqlite3.connect('waste.db')
    c = conn.cursor()
    c.execute("SELECT * FROM waste_reports")
    data = c.fetchall()
    conn.close()

    return render_template('reports.html', reports=data)

if __name__ == '__main__':
    app.run(debug=True)