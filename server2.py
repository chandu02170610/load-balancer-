from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello from Server 2 on port 5002"

app.run(port=5002, debug=True)