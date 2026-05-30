from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('team.db')
    cur = conn.cursor()

    cur.execute('''
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        available INTEGER
    )
    ''')

    # Remove old data
    cur.execute("DELETE FROM users")

    users = [
        ("Bhavani", 1),
        ("Sneha", 0),
        ("Navya", 1),
        ("Hanvika", 0)
    ]

    cur.executemany(
        "INSERT INTO users(name, available) VALUES (?, ?)",
        users
    )

    conn.commit()
    conn.close()

@app.route('/')
def home():
    conn = sqlite3.connect('team.db')
    cur = conn.cursor()

    cur.execute("SELECT * FROM users")
    users = cur.fetchall()

    conn.close()

    return render_template('index.html', users=users)

@app.route('/update/<int:user_id>', methods=['POST'])
def update(user_id):
    data = request.get_json()
    status = 1 if data['available'] else 0

    conn = sqlite3.connect('team.db')
    cur = conn.cursor()

    cur.execute(
        "UPDATE users SET available=? WHERE id=?",
        (status, user_id)
    )

    conn.commit()
    conn.close()

    return jsonify({"success": True})

if __name__ == "__main__":
    init_db()
    app.run(debug=True)