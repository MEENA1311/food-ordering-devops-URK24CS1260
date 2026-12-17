from flask import Flask,request,jsonify
import sqlite3,os
app=Flask(__name__);
# Create database folder if it does not exist
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

DB = DATA_DIR / "delivery.db"

def conn():
    c = sqlite3.connect(str(DB))
    c.row_factory = sqlite3.Row
    return c

with conn() as c:
    c.execute("""
        CREATE TABLE IF NOT EXISTS deliveries (
            order_id INTEGER PRIMARY KEY,
            status TEXT,
            delivery_partner TEXT
        )
    """)
@app.get("/health")
def health(): return {"service":"delivery-service","status":"ok"}
@app.get("/deliveries/<int:oid>")
def get_delivery(oid):
 with conn() as c: r=c.execute("SELECT * FROM deliveries WHERE order_id=?",(oid,)).fetchone()
 return jsonify(dict(r) if r else {"order_id":oid,"status":"Placed","delivery_partner":"Not assigned"})
@app.post("/deliveries/<int:oid>")
def update(oid):
 status=request.get_json().get("status","Placed")
 if status not in ALLOWED: return jsonify(error="Invalid status"),400
 partner="Demo Partner" if status in ["Out for delivery","Delivered"] else "Not assigned"
 with conn() as c: c.execute("INSERT INTO deliveries VALUES(?,?,?) ON CONFLICT(order_id) DO UPDATE SET status=excluded.status,delivery_partner=excluded.delivery_partner",(oid,status,partner))
 return jsonify(order_id=oid,status=status,delivery_partner=partner)

if __name__=="__main__": app.run(host="127.0.0.1",port=5005,debug=False)
