from flask import Flask, render_template, request, jsonify
import requests
import sqlite3
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"

def init_db():
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(BASE_DIR, "database.db")

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            type TEXT,
            input_data TEXT,
            output_data TEXT
        )
    """)

    conn.commit()
    conn.close()

init_db()

# ---------------- GROQ FUNCTION ---------------- #

def ask_groq(prompt):
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "llama-3.1-8b-instant",
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    response = requests.post(GROQ_URL, headers=headers, json=data)

    print("STATUS CODE:", response.status_code)
    print("RAW RESPONSE:", response.text)

    result = response.json()

    if "choices" in result:
        return result["choices"][0]["message"]["content"]
    else:
        return f"Groq API Error: {result}"

# ---------------- ROUTES ---------------- #

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/campaign", methods=["GET", "POST"])
def campaign():
    if request.method == "POST":
        product = request.form["product"]
        audience = request.form["audience"]
        platform = request.form["platform"]

        prompt = f"""
        Create a marketing campaign for:
        Product: {product}
        Target Audience: {audience}
        Platform: {platform}

        Include:
        - Campaign Objective
        - 5 Content Ideas
        - 3 Ad Copies
        - Call to Action
        """

        output = ask_groq(prompt)

        save_history("campaign", product + audience + platform, output)

        return render_template("campaign.html", result=output)

    return render_template("campaign.html")

@app.route("/pitch", methods=["GET", "POST"])
def pitch():
    if request.method == "POST":
        product = request.form["product"]
        customer = request.form["customer"]

        prompt = f"""
        Create a sales pitch for:
        Product: {product}
        Customer Persona: {customer}

        Include:
        - 30 second pitch
        - Value Proposition
        - Differentiators
        - Call to Action
        """

        output = ask_groq(prompt)
        save_history("pitch", product + customer, output)

        return render_template("pitch.html", result=output)

    return render_template("pitch.html")

@app.route("/lead", methods=["GET", "POST"])
def lead():
    if request.method == "POST":
        name = request.form["name"]
        budget = request.form["budget"]
        need = request.form["need"]
        urgency = request.form["urgency"]

        prompt = f"""
        Score this lead:
        Name: {name}
        Budget: {budget}
        Need: {need}
        Urgency: {urgency}

        Provide:
        - Score (0-100)
        - Reason
        - Probability of Conversion %
        """

        output = ask_groq(prompt)
        save_history("lead", name + budget + need + urgency, output)

        return render_template("lead.html", result=output)

    return render_template("lead.html")

def save_history(type_data, input_data, output_data):
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(BASE_DIR, "database.db")

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO history (type, input_data, output_data) VALUES (?, ?, ?)",
        (type_data, input_data, output_data)
    )

    conn.commit()
    conn.close()

if __name__ == "__main__":
    print("Starting Flask App...")
    app.run(debug=True)