#Task: Add a protected endpoint requiring valid JWT. Return 401 if missing, 403 if invalid role
import os
from flask import Flask, request, jsonify
from flask_bcrypt import Bcrypt
from flask_jwt_extended import (
    JWTManager,
    create_access_token,
    jwt_required,
    get_jwt_identity,
    get_jwt
)

app = Flask(__name__)
app.config['JWT_SECRET_KEY'] = os.environ.get(
    'JWT_SECRET_KEY', 'fallback_dev_key_change_in_production'
)
bcrypt = Bcrypt(app)
jwt    = JWTManager(app)

users_db = {}


@app.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    if not data or 'email' not in data or 'password' not in data:
        return jsonify({"msg": "Email and password are required"}), 400
    if data['email'] in users_db:
        return jsonify({"msg": "User already exists"}), 400

    users_db[data['email']] = {
        "password": bcrypt.generate_password_hash(
            data['password']
        ).decode('utf-8'),
        "role": data.get('role', 'user')   
    }
    return jsonify({"msg": "Registered successfully"}), 201

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    if not data or 'email' not in data or 'password' not in data:
        return jsonify({"msg": "Email and password are required"}), 400

    user = users_db.get(data['email'])
    if not user or not bcrypt.check_password_hash(user['password'], data['password']):
        return jsonify({"msg": "Invalid credentials"}), 401

    
    token = create_access_token(
        identity=data['email'],
        additional_claims={"role": user['role']}
    )
    return jsonify(access_token=token), 200

@app.route('/profile', methods=['GET'])
@jwt_required()                            
def profile():
    current_user = get_jwt_identity()       
    user = users_db.get(current_user)
    return jsonify({
        "msg":   f"Welcome {current_user}",
        "email": current_user,
        "role":  user['role']
    }), 200


@app.route('/admin', methods=['GET'])
@jwt_required()                             
def admin_only():
    claims = get_jwt()                      
    if claims.get('role') != 'admin':
        return jsonify({                   
            "msg": "Access forbidden: admin role required"
        }), 403
    return jsonify({
        "msg":   "Welcome to the admin panel",
        "users": [
            {"email": email, "role": info["role"]}
            for email, info in users_db.items()
        ]
    }), 200


@jwt.unauthorized_loader
def missing_token_callback(error):         
    return jsonify({
        "msg":   "Authorization token is missing",
        "error": "unauthorized"
    }), 401

@jwt.invalid_token_loader
def invalid_token_callback(error):          
    return jsonify({
        "msg":   "Token is invalid or has expired",
        "error": "invalid_token"
    }), 401

if __name__ == '__main__':
    app.run(debug=True)