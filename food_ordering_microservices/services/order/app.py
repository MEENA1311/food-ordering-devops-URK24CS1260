from flask import Flask,request,jsonify
import sqlite3,os,requests
from datetime import datetime
app=Flask(__name__); DB=os.getenv("DB_PATH",os.path.join(os.path.dirname(__file__),"data","orders.db")); CATALOG=os.getenv("CATALOG_URL","http://127.0.0.1:5002")
os.makedirs(os.path.dirname(DB),exist_ok=True)
def conn(): c=sqlite3.connect(DB); c.row_factory=sqlite3.Row; return c
with conn() as c: c.executescript("CREATE TABLE IF NOT EXISTS orders(id INTEGER PRIMARY KEY AUTOINCREMENT,user_id INTEGER,total REAL,created_at TEXT); CREATE TABLE IF NOT EXISTS order_items(id INTEGER PRIMARY KEY AUTOINCREMENT,order_id INTEGER,menu_item_id INTEGER,item_name TEXT,quantity INTEGER,unit_price REAL);")
def row(r): return dict(r) if r else None
@app.get("/health")
def health(): return {"service":"order-service","status":"ok"}
@app.post("/orders")
def create():
 d=request.get_json(); total=0; resolved=[]
 try:
  for x in d["items"]:
   res=requests.get(CATALOG+f"/items/{x['menu_item_id']}",timeout=5); res.raise_for_status(); item=res.json()
   q=max(1,min(int(x["quantity"]),20)); total+=item["price"]*q; resolved.append((item,q))
 except Exception: return jsonify(error="Catalog service unavailable or invalid item"),503
 with conn() as c:
  cur=c.execute("INSERT INTO orders(user_id,total,created_at) VALUES(?,?,?)",(d["user_id"],total,datetime.now().strftime("%Y-%m-%d %H:%M:%S"))); oid=cur.lastrowid
  for item,q in resolved: c.execute("INSERT INTO order_items(order_id,menu_item_id,item_name,quantity,unit_price) VALUES(?,?,?,?,?)",(oid,item["id"],item["name"],q,item["price"]))
 return jsonify(id=oid,user_id=d["user_id"],total=total),201
@app.get("/users/<int:uid>/orders")
def user_orders(uid):
 with conn() as c: return jsonify([row(x) for x in c.execute("SELECT * FROM orders WHERE user_id=? ORDER BY id DESC",(uid,))])
@app.get("/orders/<int:oid>")
def detail(oid):
 with conn() as c:
  o=row(c.execute("SELECT * FROM orders WHERE id=?",(oid,)).fetchone()); items=[row(x) for x in c.execute("SELECT * FROM order_items WHERE order_id=?",(oid,))]
 return jsonify(order=o,items=items)

if __name__=="__main__": app.run(host="127.0.0.1",port=5003,debug=False)
