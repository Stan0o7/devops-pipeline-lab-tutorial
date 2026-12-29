"""weekfive-app: a small web app that counts visits in MySQL."""
import os

import pymysql
from flask import Flask, jsonify

app = Flask(__name__)


def db_connect():
    return pymysql.connect(
        host=os.environ.get("DB_HOST", "db"),
        port=int(os.environ.get("DB_PORT", "3306")),
        user=os.environ.get("DB_USER", "app"),
        password=os.environ.get("DB_PASSWORD", ""),
        database=os.environ.get("DB_NAME", "devops_training"),
        connect_timeout=3,
    )


def count_visit():
    """Record one visit and return the total number of visits."""
    conn = db_connect()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "CREATE TABLE IF NOT EXISTS visits ("
                "id INT AUTO_INCREMENT PRIMARY KEY, "
                "visited_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)"
            )
            cur.execute("INSERT INTO visits () VALUES ()")
            cur.execute("SELECT COUNT(*) FROM visits")
            (total,) = cur.fetchone()
        conn.commit()
        return total
    finally:
        conn.close()


def db_ok():
    try:
        conn = db_connect()
        conn.ping()
        conn.close()
        return True
    except Exception:
        return False


@app.route("/")
def index():
    total = count_visit()
    version = os.environ.get("APP_VERSION", "dev")
    return (
        "<h1>DevOps Week Five app</h1>"
        f"<p>Visits: {total}</p>"
        f"<p>Version: {version}</p>"
    )


@app.route("/health")
def health():
    if db_ok():
        return jsonify(status="ok", db="ok"), 200
    return jsonify(status="degraded", db="unreachable"), 503

