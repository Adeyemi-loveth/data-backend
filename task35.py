# Build a 'books' CRUD API with consistent error shapes: {error, message, status_code}. Test with curl
from flask import Flask, jsonify, request, abort
app = Flask(__name__)
books = [
    {"id": 1, "title": "Half of a yellow sun", 
     "author": "Chimamanda Ngozi Adichie"},
]

@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Not found", "message": error.description, 
                    "status_code": 404}), 404

@app.errorhandler(400)
def bad_request(error):
    return jsonify({"error": "Bad Request", "message": error.description,
                     "status_code": 400}), 400

@app.route('/books', methods=['GET'])
def get_books():
    return jsonify(books), 200

@app.route('/books/<int:book_id>', methods=['GET'])
def get_book(book_id):
    book = next((b for b in books if b["id"] == book_id), None)
    if book is None:
        abort(404)
    return jsonify(book), 200

@app.route('/books', methods=['POST'])
def create_book():
    if not request.json or 'title' not in request.json:
        abort(400)
    new_book = {
        'id': books[-1]['id'] + 1 if books else 1,
        'title': request.json['title'],
        'author': request.json.get('author', "")
    }
    books.append(new_book)
    return jsonify(new_book), 201

@app.route('/books/<int:book_id>', methods=['PUT'])
def update_book(book_id):
    book = next((b for b in books if b["id"] == book_id), None)
    if book is None:
        abort(404)
    if not request.json:
        abort(400)
    
    book['title'] = request.json.get('title', book['title'])
    book['author'] = request.json.get('author', book['author'])
    return jsonify(book), 200

@app.route('/books/<int:book_id>', methods=['DELETE'])
def delete_book(book_id):
    global books
    book = next((b for b in books if b["id"] == book_id), None)
    if book is None:
        abort(404)
    books = [b for b in books if b["id"] != book_id]
    return jsonify({"message": "Book deleted", "status_code": 200}), 200

if __name__ == '__main__':
    app.run(port=5000)

