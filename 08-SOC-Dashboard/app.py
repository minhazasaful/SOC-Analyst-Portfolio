from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def dashboard():

    stats = {
        "total_events": 1250,
        "critical_alerts": 5,
        "high_alerts": 12,
        "medium_alerts": 28,
        "failed_logins": 45
    }

    return render_template("index.html", stats=stats)


if __name__ == "__main__":
    app.run(debug=True)

