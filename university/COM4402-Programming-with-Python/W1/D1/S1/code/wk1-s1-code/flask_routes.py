from flask import Flask, render_template_string

app = Flask(__name__)

@app.route('/')
def home():
    return render_template_string("""
    <h1>Welcome to Our App</h1>
    <p>Choose a page:</p>
    <a href="/hello">Hello Page</a> | 
    <a href="/about">About Page</a> | 
    <a href="/contact">Contact Page</a>
    """)

@app.route('/hello')
def hello():
    return render_template_string("""
    <h1>Hello, World!</h1>
    <p>Welcome to Python on the web.</p>
    <a href="/">Home</a> | 
    <a href="/about">About</a> | 
    <a href="/contact">Contact</a>
    """)

@app.route('/about')
def about():
    return render_template_string("""
    <h1>About Us</h1>
    <p>This is a simple Flask app demo.</p>
    <a href="/">Home</a> | 
    <a href="/hello">Hello</a> | 
    <a href="/contact">Contact</a>
    """)

@app.route('/contact')
def contact():
    return render_template_string("""
    <h1>Contact</h1>
    <p>Email: demo@example.com</p>
    <a href="/">Home</a> | 
    <a href="/hello">Hello</a> | 
    <a href="/about">About</a>
    """)

app.run(debug=True)
