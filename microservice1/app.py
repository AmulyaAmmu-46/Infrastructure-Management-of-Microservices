
from flask import Flask
from flask import jsonify
app = Flask(__name__)

@app.route("/")
def hello():
    return jsonify({
        "service": "Microservice 1",
        "description": "Handles user authentication and login functionality",
        "status": "running"
    })
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
