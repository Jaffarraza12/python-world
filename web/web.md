Use Flask if you want to learn how websites actually work, with routes and HTML:

pip install flask

# web.py

from flask import Flask

app = Flask(**name**)

@app.route("/")
def home():
return "<h1>Hello from Python!</h1>"

app.run(debug=True)
