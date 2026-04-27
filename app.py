from datetime import datetime
from pathlib import Path

from flask import Flask, render_template, request

app = Flask(__name__)
CAPTURE_FILE = Path("captured_inputs.csv")


@app.route("/", methods=["GET"])
def index():
    return render_template("login.html", message=None)


@app.route("/submit", methods=["POST"])
def submit():
    username = request.form.get("username", "").strip()
    password = request.form.get("password", "").strip()

    timestamp = datetime.utcnow().isoformat()
    if not CAPTURE_FILE.exists():
        CAPTURE_FILE.write_text("timestamp,username,password\n", encoding="utf-8")

    with CAPTURE_FILE.open("a", encoding="utf-8") as file:
        file.write(f"{timestamp},{username},{password}\n")

    message = "This was a phishing awareness simulation. Never enter credentials into untrusted pages."
    return render_template("login.html", message=message)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
