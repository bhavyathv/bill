from flask import Flask, render_template, request

app = Flask(__name__)

menu = {
    "Dosa": 22.50,
    "Idly": 13.00,
    "Coffee": 7.50,
    "pongal": 18.00,
    "Tea": 10.00
}

@app.route("/", methods=["GET", "POST"])
def order():
    total_price = 0
    ordered_items = []
    
    if request.method == "POST":
        customer_item = request.form.get("food_item")
        quantity = int(request.form.get("quantity", 0))
        
        if customer_item in menu and quantity > 0:
            price_per_item = menu[customer_item]
            total_price = price_per_item * quantity
            ordered_items.append({
                "name": customer_item,
                "qty": quantity,
                "price": price_per_item,
                "total": total_price
            })
            
    return render_template("index.html", menu=menu, ordered_items=ordered_items, total_price=total_price)

if __name__ == "__main__":
    app.run(debug=True)
