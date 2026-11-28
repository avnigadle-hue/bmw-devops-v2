# BMW V2 - Automated CI/CD demonstration
from flask import Flask
from monitor import get_system_health

app = Flask(__name__)

@app.route("/")
def home():
    return "BMW DevOps Monitoring System V2"

@app.route("/health")
def health():
    return {"status": "healthy"}

@app.route("/metrics")
def metrics():
    return get_system_health()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
