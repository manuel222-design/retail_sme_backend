from flask import Flask, jsonify, request

"""
Retail SME Backend API Skeleton
- Day 5: Light Refactoring
- Modules: Products, Sales, Expenses, Summary
- All routes return dummy response for testing
- Data stored temporarily in empty lists
"""

# --------------------------------------
# Initialize Flask App
# --------------------------------------
app = Flask(__name__)

# --------------------------------------
# In-memory "databases" (empty lists)
# These will hold objects temporarily
# --------------------------------------
products = []
next_product_id = 1

sales = []
next_sale_id = 1

expenses = []

# --------------------------------------
# HOME ROUTE
# --------------------------------------
@app.route('/')
def home():
    return jsonify({"message": "Retail SME Backend Running"}), 200

# --------------------------------------
# PRODUCTS ROUTES
# --------------------------------------
@app.route('/products', methods=['POST'])
def create_product():
    global next_product_id

    data = request.get_json()

    new_product = {
        "id": next_product_id,
        "name": data.get("name"),
        "buying_price": data.get("buying_price"),
        "selling_price": data.get("selling_price"),
        "quantity": data.get("quantity")
    }

    products.append(new_product)
    next_product_id += 1

    return jsonify(new_product), 201

@app.route('/products', methods=['GET'])
def get_products():
    return jsonify(products), 200

@app.route('/products/<int:product_id>', methods=['GET'])
def get_single_product(product_id):
    for product in products:
        if product["id"] == product_id:
            return jsonify(product), 200

    return jsonify({"error": "Product not found"}), 404


@app.route('/products/<int:product_id>', methods=['PUT'])
def update_product(product_id):

    data = request.get_json()

    # Find product
    for product in products:

        if product["id"] == product_id:

            # --- VALIDATE & UPDATE NAME ---
            if "name" in data:
                product["name"] = data["name"]

            # --- VALIDATE & UPDATE BUYING PRICE ---
            if "buying_price" in data:
                if data["buying_price"] < 0:
                    return jsonify({"error": "Buying price cannot be negative"}), 400
                product["buying_price"] = data["buying_price"]

            # --- VALIDATE & UPDATE SELLING PRICE ---
            if "selling_price" in data:
                if data["selling_price"] <= product["buying_price"]:
                    return jsonify({"error": "Selling price must be greater than buying price"}), 400
                product["selling_price"] = data["selling_price"]

            # --- VALIDATE & UPDATE QUANTITY ---
            if "quantity" in data:
                if data["quantity"] < 0:
                    return jsonify({"error": "Quantity cannot be negative"}), 400
                product["quantity"] = data["quantity"]

            return jsonify(product), 200

    # Product not found
    return jsonify({"error": "Product not found"}), 404

@app.route('/products/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):

    for product in products:
        if product["id"] == product_id:
            products.remove(product)
            return jsonify({"message": "Product deleted successfully"}), 200

    return jsonify({"error": "Product not found"}), 404
# SALES ROUTES
# --------------------------------------
@app.route('/sales', methods=['POST'])
def create_sale():
    global next_sale_id

    data = request.get_json()
    product_id = data.get("product_id")
    quantity_sold = data.get("quantity")

    # Find the product
    for product in products:
        if product["id"] == product_id:

            # Check stock availability
            if product["quantity"] < quantity_sold:
                return jsonify({"error": "Insufficient stock"}), 400

            # Reduce stock
            product["quantity"] -= quantity_sold

            # Calculate totals
            total_amount = product["selling_price"] * quantity_sold
            profit = (product["selling_price"] - product["buying_price"]) * quantity_sold

            new_sale = {
                "id": next_sale_id,
                "product_id": product_id,
                "quantity": quantity_sold,
                "total_amount": total_amount,
                "profit": profit
            }

            sales.append(new_sale)
            next_sale_id += 1

            return jsonify(new_sale), 201

    return jsonify({"error": "Product not found"}), 404

@app.route('/sales', methods=['GET'])
def get_sales():
    return jsonify(sales), 200

# --------------------------------------
# EXPENSES ROUTES
# --------------------------------------
@app.route('/expenses', methods=['POST'])
def create_expense():
    # TODO: Implement expense creation logic later
    return jsonify({"message": "Not implemented yet"}), 200

@app.route('/expenses', methods=['GET'])
def get_expenses():
    # TODO: Implement get all expenses logic later
    return jsonify({"message": "Not implemented yet"}), 200

# --------------------------------------
# SUMMARY ROUTE
# --------------------------------------
@app.route('/summary', methods=['GET'])
def get_summary():
    # TODO: Implement summary calculation logic later
    return jsonify({"message": "Not implemented yet"}), 200

# --------------------------------------
# RUN APP
# --------------------------------------
if __name__ == '__main__':
    app.run(debug=True)
