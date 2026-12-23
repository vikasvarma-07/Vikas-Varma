from flask import flask,jsonify
import os
app = Flsak(_name_)

#grocery products
products = {
{"id": 1, "name": "Rice", "price": 60},
{"id": 2, "name": "Milk", "price": 30},
{"id": 3, "name": "Sugar", "price": 45},
{"id": 4, "name": "Tomatoes", "price": 40},
{"id": 5, "name": "Potatoes", "price": 35},
}
cart = []
orders = []

#Home page
@app.route("/")
def home():
  return """
  <h1>ONLINE GROCERTY DELIVERY</h1>
  <h2>Welcome to Grocery Store</h2>
  <p>Python Flask Cloud Application</p>
  <a href="/products">View Product</a><br><br>
  <a herf="/cart'>View Cart</a><br><br>

#view products
@app.route ("?product")
def view_products():
  return jsonify(products)

#add rice to cart
@app.route("/cart")
def add_cart():
  cart.append(products[0])
  return jsonify({
    "message": "Rice added to cart",
    "cart": cart
})

#place order
@app.route("/orders")
def place_order():

  if not cart:
    return jsonify({"message": "cart is empty"})
  total = sum(item["price"] for item in cart)
  
  order = {
        "order_id": len(order) + 1,
        "total": total,
        "status": "order confirmed"
}
order.append(order)
cart.clear()

return jsonify(order)

#run application
if __name__== "__main__":
    app.run(
         host="0.0.0.0",
         port=int(os.environ.get("PORT", 50000))
)