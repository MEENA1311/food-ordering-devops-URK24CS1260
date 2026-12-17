from flask import Flask,jsonify
import sqlite3,os
app=Flask(__name__); DB=os.getenv("DB_PATH",os.path.join(os.path.dirname(__file__),"data","payments.db"))
os.makedirs(os.path.dirname(DB),exist_ok=True)
def conn(): c=sqlite3.connect(DB); c.row_factory=sqlite3.Row; return c
with conn() as c: c.execute("CREATE TABLE IF NOT EXISTS payments(order_id INTEGER PRIMARY KEY,status TEXT NOT NULL DEFAULT 'Pending')")
@app.get("/health")
def health(): return {"service":"payment-service","status":"ok"}
@app.get("/payments/<int:oid>")
def status(oid):
 with conn() as c: r=c.execute("SELECT status FROM payments WHERE order_id=?",(oid,)).fetchone()
 return jsonify(status=r["status"] if r else "Pending")
@app.post("/payments/<int:oid>")
def pay(oid):
 with conn() as c: c.execute("INSERT INTO payments(order_id,status) VALUES(?,'Paid (Demo)') ON CONFLICT(order_id) DO UPDATE SET status='Paid (Demo)'",(oid,))
 return jsonify(order_id=oid,status="Paid (Demo)",message="Simulation only; no real payment.")

if __name__=="__main__": app.run(host="127.0.0.1",port=5004,debug=False)
