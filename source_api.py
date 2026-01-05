from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/employees")
def employees():
    return jsonify([
        {"id": 1, "name": "Ritik", "dept": "IT", "salary": 60000},
        {"id": 2, "name": "Aman", "dept": "HR", "salary": 45000}
    ])

if __name__ == "__main__":
    app.run(port=5000)
