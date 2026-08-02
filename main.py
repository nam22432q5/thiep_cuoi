from flask import Flask, send_from_directory
import os, webbrowser, threading

app = Flask(__name__, static_folder='.')

@app.route('/')
def index():
    return send_from_directory('.', 'thiepmoi.html')

@app.route('/<path:filename>')
def static_files(filename):
    return send_from_directory('.', filename)

def open_browser():
    webbrowser.open('http://localhost:5000')

if __name__ == '__main__':

    app.run(host='0.0.0.0', port=5000, debug=False)