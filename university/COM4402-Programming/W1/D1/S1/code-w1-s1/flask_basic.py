from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello, World! Welcome to Python on the web."

@app.route('/hello')
def hello():
    return "You are on the hello page."

app.run()