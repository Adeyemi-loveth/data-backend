##Task: Build a CRUD API for a 'products' resource: Create, Read (list + detail), Update, Delete. Proper HTTP verbs
from flask import Flask, request, jsonify, abort
app = Flask(__name__)
products = [
    {"id": 1, "name": "Laptop", "price": 999.95},
    {"id": 2, "name": "Mouse", "price": 25.50}
]
next_product_id = 3
@app.route('/products', methods=['GET'])
def list_products():
    return jsonify({"products": products})

@app.route('/products/<int:product_id>', methods=['GET'])
def get_products(product_id):
    product = next((p for p in products if p['id'] == product_id), None)
    if product is None:
        abort(404, description= "Product not found")
    return jsonify(product)

@app.route('/products', methods=['POST'])
def create_product():
    global next_product_id
    if not request.json or 'name' not in request.json or 'price' not in request.json:
        abort(400, description= "Missing name or price")
    new_product = {
        'id': next_product_id,
        'name': request.json['name'],
        'price': request.json['price']
    }
    products.append(new_product)
    next_product_id += 1
    return jsonify(new_product), 201

@app.route('/products/<int:product_id>', methods=['PUT'])
def update_product(product_id):
    product = next((p for p in products if p['id'] == product_id), None)
    if product is None:
        abort(404, description= "Product not found")
    if not request.json:
        abort(400, description= "Request must be json")
    
    product['name'] = request.json.get('name', product['name'])
    product['price'] = request.json.get('price', product['price'])

    return jsonify(product), 200

@app.route('/products/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    product = next((p for p in products if p['id'] == product_id), None)
    if product is None:
        abort(404, description="Product not found")

    products.remove(product)
    return jsonify({'result': True, 'message': 'Product deleted'})

@app.errorhandler(404)
def resource_not_found(e):
    return jsonify(error=str(e)), 404

if __name__ == '__main__':
    app.run(debug=True)


