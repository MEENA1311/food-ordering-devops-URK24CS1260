
from flask import Flask, request, jsonify
import sqlite3
from pathlib import Path

app = Flask(__name__)

# Database folder
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

DB = DATA_DIR / "delivery.db"

# Allowed delivery statuses
ALLOWED = [
    "Placed",
    "Preparing",
    "Out for delivery",
    "Delivered"
]

# Database connection
def conn():
    c = sqlite3.connect(str(DB))
    c.row_factory = sqlite3.Row
    return c

# Create table
with conn() as c:
    c.execute("""
        CREATE TABLE IF NOT EXISTS deliveries (
            order_id INTEGER PRIMARY KEY,
            status TEXT,
            delivery_partner TEXT
        )
    """)

# Health check
@app.get("/health")
def health():
    return {
        "service": "delivery-service",
        "status": "ok"
    }

# Get delivery details
@app.get("/deliveries/<int:oid>")
def get_delivery(oid):
    with conn() as c:
        r = c.execute(
            "SELECT * FROM deliveries WHERE order_id=?",
            (oid,)
        ).fetchone()

    return jsonify(
        dict(r) if r else {
            "order_id": oid,
            "status": "Placed",
            "delivery_partner": "Not assigned"
        }
    )

# Update delivery status
@app.post("/deliveries/<int:oid>")
def update(oid):
    data = request.get_json(silent=True) or {}
    status = data.get("status", "Placed")

    if status not in ALLOWED:
        return jsonify(error="Invalid status"), 400

    partner = (
        "Demo Partner"
        if status in ["Out for delivery", "Delivered"]
        else "Not assigned"
    )

    with conn() as c:
        c.execute("""
            INSERT INTO deliveries
            (order_id, status, delivery_partner)
            VALUES (?, ?, ?)
            ON CONFLICT(order_id)
            DO UPDATE SET
                status=excluded.status,
                delivery_partner=excluded.delivery_partner
        """, (oid, status, partner))

    return jsonify(
        order_id=oid,
        status=status,
        delivery_partner=partner
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5005)
