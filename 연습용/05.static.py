from flask import Flask
from flask import render_template
app = Flask(__name__)

@app.route('/')
def hello_flask():
    html = render_template('index_static.html')
    return html