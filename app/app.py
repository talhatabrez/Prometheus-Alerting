from flask import Flask, Response
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

# Prometheus Metrics
REQUESTS = Counter('http_requests_total', 'Total HTTP requests', ['endpoint', 'status'])

@app.route('/')
def home():
    REQUESTS.labels(endpoint='/', status='200').inc()
    return "App is healthy! Visit /cause-error to trigger alerts."

@app.route('/cause-error')
def cause_error():
    # Record a 500 server error
    REQUESTS.labels(endpoint='/cause-error', status='500').inc()
    return "Error triggered!", 500

@app.route('/metrics')
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5010)