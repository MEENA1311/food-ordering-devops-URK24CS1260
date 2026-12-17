from flask import Flask,jsonify
import sqlite3,os
app=Flask(__name__); DB=os.getenv("DB_PATH",os.path.join(os.path.dirname(__file__),"data","catalog.db"))
os.makedirs(os.path.dirname(DB),exist_ok=True)
def conn(): c=sqlite3.connect(DB); c.row_factory=sqlite3.Row; return c
with conn() as c:
 c.executescript("CREATE TABLE IF NOT EXISTS restaurants(id INTEGER PRIMARY KEY,name TEXT,location TEXT); CREATE TABLE IF NOT EXISTS menu_items(id INTEGER PRIMARY KEY,restaurant_id INTEGER,name TEXT,description TEXT,price REAL);")
 if c.execute("SELECT COUNT(*) FROM restaurants").fetchone()[0]==0:
  c.executemany("INSERT INTO restaurants VALUES(?,?,?)",[(1,"Campus Cafe","Karunya Campus"),(2,"Spice Garden","Coimbatore"),(3,"Green Bowl","Coimbatore")])
  c.executemany("INSERT INTO menu_items VALUES(?,?,?,?,?)",[(1,1,"Veg Sandwich","Grilled sandwich with fresh vegetables",70),(2,1,"Masala Tea","Hot tea with Indian spices",20),(3,2,"Paneer Fried Rice","Rice tossed with paneer and vegetables",140),(4,2,"Veg Noodles","Stir-fried noodles",110),(5,3,"Fruit Bowl","Seasonal fresh fruits",90),(6,3,"Sprout Salad","Healthy sprouts and vegetables",80)])
def row(r): return dict(r) if r else None
@app.get("/health")
def health(): return {"service":"catalog-service","status":"ok"}
@app.get("/restaurants")
def restaurants():
 with conn() as c: return jsonify([row(x) for x in c.execute("SELECT * FROM restaurants ORDER BY name")])
@app.get("/restaurants/<int:rid>")
def restaurant(rid):
 with conn() as c:
  r=row(c.execute("SELECT * FROM restaurants WHERE id=?",(rid,)).fetchone())
  items=[row(x) for x in c.execute("SELECT * FROM menu_items WHERE restaurant_id=? ORDER BY name",(rid,))]
 return jsonify(restaurant=r,items=items)
@app.get("/items/<int:iid>")
def item(iid):
 with conn() as c: r=row(c.execute("SELECT * FROM menu_items WHERE id=?",(iid,)).fetchone())
 return (jsonify(r),200) if r else (jsonify(error="Not found"),404)

if __name__=="__main__": app.run(host="127.0.0.1",port=5002,debug=False)
