import logging
import os

import psycopg
from dotenv import load_dotenv
from flask import Flask, jsonify, request

from db import get_pool

load_dotenv()

logging.basicConfig(level=logging.INFO)
log = logging.getLogger(__name__)

app = Flask(__name__)


@app.get("/")
def index():
    return "Welcome to the Python App!"


@app.get("/healthz")
def healthz():
    return "OK", 200


@app.get("/db-check")
def db_check():
    try:
        with get_pool().connection(timeout=5) as conn:
            now = conn.execute("SELECT NOW()").fetchone()[0]
        return f"DB connection successful: {now}", 200
    except psycopg.Error as error:
        log.error("DB connection failed: %s", error)
        return "Database connection failed", 500


@app.post("/db-write-test")
def db_write_test():
    payload = request.get_json(silent=True)

    if not isinstance(payload, dict):
        return jsonify({"error": "A JSON object is required"}), 400

    message = payload.get("message")

    if not isinstance(message, str) or not message.strip():
        return jsonify({"error": "A non-empty message is required"}), 400

    try:
        with get_pool().connection() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS persistence_test (
                    id SERIAL PRIMARY KEY,
                    message TEXT NOT NULL
                )
            """)
            row = conn.execute(
                "INSERT INTO persistence_test (message) VALUES (%s) RETURNING id, message",
                (message.strip(),),
            ).fetchone()

        return jsonify({"id": row[0], "message": row[1]}), 201
    except psycopg.Error as error:
        log.error("Database write failed: %s", error)
        return jsonify({"error": "Database write failed"}), 500


@app.get("/db-read-test")
def db_read_test():
    try:
        with get_pool().connection() as conn:
            rows = conn.execute(
                "SELECT id, message FROM persistence_test ORDER BY id"
            ).fetchall()

        return jsonify([
            {"id": row[0], "message": row[1]} for row in rows
        ]), 200
    except psycopg.Error as error:
        log.error("Database read failed: %s", error)
        return jsonify({"error": "Database read failed"}), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "3000"))
    log.info("App is running on port %s", port)
    app.run(host="0.0.0.0", port=port)