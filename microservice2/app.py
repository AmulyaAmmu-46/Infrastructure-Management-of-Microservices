from flask import Flask, render_template

app = Flask(__name__, static_folder='static', template_folder='templates')

@app.route('/')
def dashboard():
    return render_template('status.html')

@app.route('/status')
def status():
    data = {
    "description": "Handles backend operations.",
    "service": "Microservice 2",
    "status": "running"
}

    return render_template("status.html", data=data)

if __name__ == '__main__':
   app.run(host="0.0.0.0", port=5002, debug=True)
