## Add POST endpoint to Flask app: accept JSON body, validate required fields, return 400 on bad input
from flask import Flask, request, jsonify

app = Flask(__name__)

required_fields = ['username', 'email', 'password']

@app.route('/register', methods=['POST'])
def register_user():
    if not request.is_json:
        return jsonify({"error": "Request must be JSON"}), 400
    
    data = request.get_json()

    for field in required_fields:
        if field not in data or not data[field]:
            return jsonify({"error": f"Missing or empty required field: {field}"}), 400
        
    return jsonify({
        "message": "User registered successfully",
        "user_data": {
            "username": data['username'],
            "email": data['email']
        }
    }), 201 

if __name__ == '__main__':
    app.run(debug=True)