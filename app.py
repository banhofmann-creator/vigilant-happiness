from flask import Flask, jsonify
import os
import platform

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Hello from Docker!</h1><p>Everything is working.</p><p><a href='/info'>/info</a></p>"

@app.route("/info")
def info():
    return jsonify({
        "status": "ok",
        "python": platform.python_version(),
        "platform": platform.system(),
        "hostname": os.environ.get("HOSTNAME", "unknown"),
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
