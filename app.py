from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <h1>🐳 Containerized Flask App</h1>
    <p>Running inside Docker + Kubernetes</p>
    <p>DevOps Internship — Task 03 — Meerab Draz</p>
    '''

@app.route('/health')
def health():
    return {'status': 'healthy', 'container': 'running'}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)