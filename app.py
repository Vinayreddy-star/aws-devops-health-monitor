from flask import Flask
import psutil
app = Flask(__name__)

@app.route('/')
def dashboard():
    return f"CPU: {psutil.cpu_percent()}% | Mem: {psutil.virtual_memory().percent}%"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
