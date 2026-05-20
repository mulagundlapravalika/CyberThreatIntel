from flask import Flask, render_template, jsonify
import random

app = Flask(__name__)

# Dashboard page
@app.route("/")
@app.route("/dashboard")
def dashboard():

    threats = [
        {"name": "Phishing", "risk": "High", "count": random.randint(50, 150)},
        {"name": "Ransomware", "risk": "Critical", "count": random.randint(30, 100)},
        {"name": "Malware", "risk": "Medium", "count": random.randint(20, 90)},
        {"name": "DDoS", "risk": "Low", "count": random.randint(10, 60)}
    ]

    risk_score = random.randint(60, 95)
    alerts = random.randint(5, 30)

    return render_template(
        "dashboard.html",
        threats=threats,
        risk_score=risk_score,
        alerts=alerts
    )


# Auto update API
@app.route("/get_data")
def get_data():

    data = {
        "risk_score": random.randint(60, 95),
        "alerts": random.randint(5, 30),
        "counts": [
            random.randint(50,150),
            random.randint(30,100),
            random.randint(20,90),
            random.randint(10,60)
        ]
    }

    return jsonify(data)


if __name__ == "__main__":
    app.run(debug=True)