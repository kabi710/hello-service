from flask import Flask
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def home():
    return f"Hello from my Ubuntu server! (v2) Server time: {datetime.now()}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

