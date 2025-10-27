# auth-service/main.py
from flask import Flask, request, jsonify
from otel_config import init_tracer

init_tracer("auth-service")

app = Flask(__name__)

@app.route('/auth', methods=['POST', 'GET'])
def auth():
    user_id = request.headers.get('X-User-ID')
    if not user_id:
        return jsonify({"error": "Missing X-User-ID"}), 401
    return jsonify({"status": "ok", "user": user_id})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8081)