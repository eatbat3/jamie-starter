import os
from flask import Flask, jsonify
from sqlalchemy import text
from sqlalchemy import create_engine

app = Flask(__name__)
db_url = os.environ.get("SQLALCHEMY_DATABASE_URI")
engine = create_engine(db_url, pool_pre_ping=True)

@app.get("/api/health")
def health():
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return jsonify(status="ok"), 200
    except Exception as e:
        return jsonify(status="error", error=str(e)), 500

@app.get("/api/hello")
def hello():
    return jsonify(message="Hello from Flask inside Docker 👋"), 200

if __name__ == "__main__":
    # Dev server with reload
    app.run(host="0.0.0.0", port=5000, debug=True)
