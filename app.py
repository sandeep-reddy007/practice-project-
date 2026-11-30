
from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>Hello World!</h1><h2>Welcome to my Python Flask Application</h2><h3>This is my v3-version</h3>"

@app.route('/about')
def about():
    return "<h1>This is my first Python application!</h1>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
