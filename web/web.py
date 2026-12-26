# web.py
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Hello from Python!</h1>"

app.run(debug=True)