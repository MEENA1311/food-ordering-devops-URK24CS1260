import os
import requests
from flask import Flask, render_template, request, redirect, url_for, flash, session

app = Flask(__name__)
app.secret_key = os.environ["5411c3e73366b6719fb2a044e3c61a00999557dba44ed0b9d669ae1a9ad7844e"]

USERS = os.environ["https://food-user-service.onrender.com"].rstrip("/")
CATALOG = os.environ["https://food-catlog-service.onrender.com"].rstrip("/")
ORDERS = os.environ["https://food-order-service-pcbp.onrender.com"].rstrip("/")
PAYMENTS = os.environ["https://food-payment-service.onrender.com"].rstrip("/")
DELIVERY = os.environ["https://food-delivery-service-aq3a.onrender.com"].rstrip("/")
def get(url):
    r=requests.get(url,timeout=8); r.raise_for_status(); return r.json()
def post(url,data):
    r=requests.post(url,json=data,timeout=8); r.raise_for_status(); return r.json()
@app.context_processor
def cart_count(): return {"cart_count":sum(session.get("cart",{}).values())}
@app.route("/")
def home(): return render_template("home.html",restaurants=get(CATALOG+"/restaurants"))
@app.route("/register",methods=["GET","POST"])
def register():
    if request.method=="POST":
        try:
            u=post(USERS+"/users",{"name":request.form.get("name","").strip(),"email":request.form.get("email","").strip().lower()})
            session["user_id"]=u["id"]; session["user_name"]=u["name"]; flash("Registration successful.","success")
            return redirect(url_for("home"))
        except requests.HTTPError: flash("Email may already be registered. Try another email.","error")
    return render_template("register.html")
@app.route("/restaurants/<int:rid>")
def restaurant_menu(rid):
    data=get(CATALOG+f"/restaurants/{rid}")
    if not data.get("restaurant"): flash("Restaurant not found.","error"); return redirect(url_for("home"))
    return render_template("menu.html",restaurant=data["restaurant"],items=data["items"])
@app.route("/cart/add/<int:item_id>",methods=["POST"])
def add_to_cart(item_id):
    try: get(CATALOG+f"/items/{item_id}")
    except requests.HTTPError: flash("Menu item not found.","error"); return redirect(url_for("home"))
    cart=session.get("cart",{}); key=str(item_id); cart[key]=cart.get(key,0)+1; session["cart"]=cart
    flash("Item added to cart.","success"); return redirect(request.referrer or url_for("home"))
@app.route("/cart")
def view_cart():
    rows=[]; total=0; cart=session.get("cart",{})
    for item_id,qty in cart.items():
        try: item=get(CATALOG+f"/items/{item_id}"); subtotal=item["price"]*qty
        except requests.HTTPError: continue
        rows.append({"item":item,"quantity":qty,"subtotal":subtotal}); total+=subtotal
    return render_template("cart.html",rows=rows,total=total)
@app.route("/cart/update",methods=["POST"])
def update_cart():
    cart=session.get("cart",{})
    for key in list(cart):
        try: qty=max(0,min(int(request.form.get(key,0)),20))
        except ValueError: qty=0
        if qty==0: cart.pop(key,None)
        else: cart[key]=qty
    session["cart"]=cart; flash("Cart updated.","success"); return redirect(url_for("view_cart"))
@app.route("/checkout",methods=["POST"])
def checkout():
    if not session.get("user_id"): flash("Register before ordering.","error"); return redirect(url_for("register"))
    cart=session.get("cart",{})
    if not cart: flash("Your cart is empty.","error"); return redirect(url_for("view_cart"))
    items=[{"menu_item_id":int(k),"quantity":v} for k,v in cart.items()]
    try:
        order=post(ORDERS+"/orders",{"user_id":session["user_id"],"items":items})
        session["cart"]={}; flash(f"Order #{order['id']} placed successfully.","success")
        return redirect(url_for("order_detail",order_id=order["id"]))
    except requests.RequestException: flash("Could not place order. Please try again.","error"); return redirect(url_for("view_cart"))
@app.route("/orders")
def orders():
    if not session.get("user_id"): return redirect(url_for("register"))
    return render_template("orders.html",orders=get(ORDERS+f"/users/{session['user_id']}/orders"))
@app.route("/orders/<int:order_id>")
def order_detail(order_id):
    if not session.get("user_id"): return redirect(url_for("register"))
    data=get(ORDERS+f"/orders/{order_id}")
    if not data.get("order") or data["order"]["user_id"]!=session["user_id"]: flash("Order not found.","error"); return redirect(url_for("orders"))
    order=data["order"]; order["payment_status"]=get(PAYMENTS+f"/payments/{order_id}")["status"]
    delivery=get(DELIVERY+f"/deliveries/{order_id}"); order["status"]=delivery["status"]; order["delivery_partner"]=delivery["delivery_partner"]
    return render_template("order_detail.html",order=order,items=data["items"])
@app.route("/orders/<int:order_id>/pay",methods=["POST"])
def pay_order(order_id):
    post(PAYMENTS+f"/payments/{order_id}",{}); flash("Demo payment marked as paid.","success"); return redirect(url_for("order_detail",order_id=order_id))
@app.route("/orders/<int:order_id>/track",methods=["POST"])
def update_tracking(order_id):
    post(DELIVERY+f"/deliveries/{order_id}",{"status":request.form.get("status","Placed")})
    flash("Delivery status updated.","success"); return redirect(url_for("order_detail",order_id=order_id))
@app.route("/logout")
def logout(): session.clear(); return redirect(url_for("home"))
if __name__=="__main__": app.run(host="0.0.0.0",port=8000)
