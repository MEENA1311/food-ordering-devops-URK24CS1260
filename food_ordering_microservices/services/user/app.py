from flask import Flask,request,jsonify
import sqlite3,os
app=Flask(__name__); DB=os.getenv("DB_PATH",os.path.join(os.path.dirname(__file__),"data","users.db"))
os.makedirs(os.path.dirname(DB),exist_ok=True)
def conn(): c=sqlite3.connect(DB); c.row_factory=sqlite3.Row; return c
with conn() as c: c.execute("CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY AUTOINCREMENT,name TEXT NOT NULL,email TEXT UNIQUE NOT NULL)")
@app.get("/health")
def health(): return {"service":"user-service","status":"ok"}
@app.post("/users")
def create():
 d=request.get_json()
 if not d.get("name") or not d.get("email"): return jsonify(error="Name and email required"),400
 try:
  with conn() as c: cur=c.execute("INSERT INTO users(name,email) VALUES(?,?)",(d["name"],d["email"]))
  return jsonify(id=cur.lastrowid,name=d["name"],email=d["email"]),201
 except sqlite3.IntegrityError: return jsonify(error="Email already exists"),409

if __name__=="__main__": app.run(host="127.0.0.1",port=5001,debug=False)
