from flask import Flask, jsonify
import os
import redis

app = Flask(__name__)

# -----------------------------
# Redis config
# -----------------------------
redis_host = os.getenv("REDIS_HOST", "redis")
redis_port = int(os.getenv("REDIS_PORT", 6379))

try:
    r = redis.Redis(host=redis_host, port=redis_port, decode_responses=True)
    r.ping()
    redis_status = "connected"
except redis.exceptions.ConnectionError:
    redis_status = "not connected"

# -----------------------------
# Routes
# -----------------------------
@app.route('/')
def hello():
    return jsonify({
        "message": "Hello World!",
        "status": "running"
    })

@app.route('/health')
def health():
    # เช็ค PostgreSQL ผ่าน DATABASE_URL
    db_status = "connected" if os.getenv('DATABASE_URL') else "not configured"
    
    return jsonify({
        "status": "healthy" if db_status == "connected" and redis_status == "connected" else "unhealthy",
        "database": db_status,
        "redis": redis_status
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
