##Add cursor-based pagination to your API. Compare with offset-based — write down tradeoffs of each
##Task: Add pagination to your products API: implement offset-based 
#  with page and per_page params
import math
from flask import Flask, request, jsonify, abort
app = Flask(__name__)
products = [
   {"id": 1, "name": "Laptop",   "price": 999.95},
    {"id": 2, "name": "Mouse",    "price": 25.50},
    {"id": 3, "name": "Keyboard", "price": 49.99},
    {"id": 4, "name": "Monitor",  "price": 349.00},
    {"id": 5, "name": "Webcam",   "price": 89.99},
]
next_product_id = 6

@app.route('/products', methods=['GET'])
def list_products():
    try:
        page = int(request.args.get('page', 1))
        per_page = int(request.args.get('per_page', 2))
    except ValueError:
        abort(400, description="Page and per_page must be integers")

    page = max(1, page)
    per_page = min(max(1, per_page), 100)

    start = (page - 1) * per_page
    end = start + per_page
    paginated_products = products[start:end]
    total_items = len(products)
    total_pages = math.ceil(total_items / per_page)

    return jsonify({
        "products": paginated_products,
        "meta": {
            "page": page,
            "per_page": per_page,
            "total_items": total_items,
            "total_pages": total_pages,
            "has_next": page < total_pages,
            "has_prev": page > 1
        }
    })

@app.route('/products/cursor', methods=['GET'])
def list_products_cursor():
    try:
        limit = int(request.args.get('limit', 2))
    except ValueError:
        abort(400, description="limit must be an integer")
    limit = min(max(1, limit), 100)
    cursor = request.args.get('cursor', None)
    if cursor is not None:
        try:
            cursor = int(cursor)
        except ValueError:
            abort(400, description="cursor must be an integer") 
        cursor_index = next(
            (i for i, p in enumerate(products) if p['id'] == cursor), None
        )
        if cursor_index is None:
            abort(404, description="cursor product id not found")
        start = cursor_index + 1
    else:
        start = 0
    page_items = products[start:start +limit]
    next_cursor = page_items[-1]['id'] if len(page_items) == limit else None

    return jsonify({
        "products": page_items,
        "meta": {
            "limit": limit,
            "next_cursor": next_cursor,
            "has_next": next_cursor is not None
        }
    })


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






