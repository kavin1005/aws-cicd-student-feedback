
from flask import Flask, request, redirect, render_template_string
import json
import os
from datetime import datetime

app = Flask(__name__)

DATA_FILE = "feedback.json"

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Student Feedback</title>
    <style>
        body {
            font-family: Arial;
            background: #f0f2f5;
            text-align: center;
            padding: 40px;
        }
        .container {
            background: white;
            padding: 25px;
            max-width: 400px;
            margin: auto;
            border-radius: 10px;
        }
        input, textarea, button {
            width: 90%;
            padding: 10px;
            margin: 10px;
        }
        button {
            background: #2563eb;
            color: white;
            border: none;
            cursor: pointer;
        }
    </style>
</head>
<body>
    <div class="container">
        <h2>Student Feedback Form</h2>
        <form method="POST" action="/submit">
            <input name="name" placeholder="Student Name" required>
            <input name="email" type="email" placeholder="Email" required>
            <textarea name="feedback" placeholder="Enter Feedback" required></textarea>
            <button type="submit">Submit Feedback</button>
        </form>
        <p><a href="/feedback">View Feedback</a></p>
    </div>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/submit", methods=["POST"])
def submit():
    feedbacks = []

    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            feedbacks = json.load(file)

    feedbacks.append({
        "name": request.form["name"],
        "email": request.form["email"],
        "feedback": request.form["feedback"],
        "date": datetime.now().isoformat()
    })

    with open(DATA_FILE, "w") as file:
        json.dump(feedbacks, file, indent=4)

    return redirect("/feedback")

@app.route("/feedback")
def view_feedback():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            feedbacks = json.load(file)
    else:
        feedbacks = []

    return render_template_string("""
        <h2>Submitted Feedback</h2>
        {% for item in feedbacks %}
            <p><b>{{ item.name }}</b> - {{ item.email }}</p>
            <p>{{ item.feedback }}</p>
            <hr>
        {% endfor %}
        <a href="/">Back to Home</a>
    """, feedbacks=feedbacks)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
