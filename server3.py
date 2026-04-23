from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello from Server 3 on port 5003"

app.run(port=5003, debug=True)
