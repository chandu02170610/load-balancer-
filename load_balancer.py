from flask import Flask, render_template, jsonify
import requests

app = Flask(__name__)

servers = [
    "http://127.0.0.1:5001",
    "http://127.0.0.1:5002",
    "http://127.0.0.1:5003"
]

current = 0

# Track loads (users/requests)
request_count = {
    "Server 1": 0,
    "Server 2": 0,
    "Server 3": 0
}

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/request')
def balance():
    global current

    server = servers[current]
    server_name = f"Server {current+1}"

    current = (current + 1) % len(servers)

    try:
        requests.get(server)
        request_count[server_name] += 1
        return f"{server_name} handled request"
    except:
        return "Server Down!"

@app.route('/data')
def data():
    return jsonify(request_count)

app.run(port=8000, debug=True)
