# order-service/main.py
import sqlite3
import json
from datetime import datetime
from flask import Flask, request, jsonify
from otel_config import init_tracer

init_tracer("order-service")

app = Flask(__name__)

DB_PATH = "/tmp/orders.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute('''CREATE TABLE IF NOT EXISTS orders (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id TEXT NOT NULL,
        created_at TEXT NOT NULL
    )''')
    conn.close()

@app.route('/order', methods=['POST'])
def create_order():
    user_id = request.headers.get('X-User-ID')
    if not user_id:
        return jsonify({"error": "Missing X-User-ID"}), 401

    now = datetime.utcnow().isoformat() + "Z"
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("INSERT INTO orders (user_id, created_at) VALUES (?, ?)", (user_id, now))
    order_id = cur.lastrowid
    conn.commit()
    conn.close()

    return jsonify({
        "id": order_id,
        "user_id": user_id,
        "time": now
    })

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=8082)