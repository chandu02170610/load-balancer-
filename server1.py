from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello from Server 1 on port 5001"

app.run(port=5001, debug=True)
