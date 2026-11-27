from flask import Flask, jsonify
app = Flask(__name__)
@app.route('/')
def home():
    return """
    <h1>Welcome to DevOps Task Manager!</h1>
    <h3>Application Status: Running</h3>
    <p>Environment: Development</p>
    <p>Version: 1.0</p>
    """
@app.route('/health')
def health():
    return jsonify({
        "status": "healthy",
        "application": "DevOps Task Manager"
    })
@app.route('/info')
def info():
    return jsonify({
        "project": "DevOps Task Manager",
        "version": "1.0",
        "technology": "Python Flask",
        "purpose": "DevOps CI/CD Learning Project"
    })
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)