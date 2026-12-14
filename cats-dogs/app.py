import os
from flask import Flask, request
from prometheus_client import Counter, generate_latest

app = Flask(__name__)

REQUESTS = Counter(
    "app_requests_total",
    "Total application requests"
)

VERSION = os.getenv("APP_VERSION", "1.0")

@app.route("/")
def home():
    REQUESTS.inc()
    animal = request.args.get("animal", "")
    animal = animal if animal in ["Cat", "Dog"] else ""

    return f"""
    <html>
    <body style="text-align:center;font-family:Arial;
    background:#e8f0fe;padding:60px;">
    <h1>Cats vs Dogs</h1>
    <h3>Choose your favourite animal</h3>
    <a href="/?animal=Cat"><button>Cat</button></a>
    <a href="/?animal=Dog"><button>Dog</button></a>
    <h2>{animal}</h2>
    <p>Application Version: {VERSION}</p>
    <p>Environment: {os.getenv("APP_ENV", "development")}</p>
    <p>Deployed using Kubernetes</p>
    </body>
    </html>
    """

@app.route("/health")
def health():
    return {"status": "healthy"}

@app.route("/metrics")
def metrics():
    return generate_latest(), 200, {
        "Content-Type": "text/plain"
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
