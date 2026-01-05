from flask import Flask, jsonify
import sqlite3

app = Flask(__name__)

@app.route("/employees")
def get_employees():
    conn = sqlite3.connect("enterprise.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM employees")
    rows = cursor.fetchall()
    conn.close()
    return jsonify(rows)

if __name__ == "__main__":
    app.run(port=7000, debug=True)
