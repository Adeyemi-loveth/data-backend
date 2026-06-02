from flask import Flask, request, jsonify

app = Flask(__name__)
@app.route('/user', methods=['POST'])
def create_user():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Invalid json"}), 400
    
    required_data = ["name", "email","age"]
    for i in required_data:
        if i not in data:
            return jsonify({"error": f"missing  required data, '{i}' "}), 400

    
    
if __name__ == '__main__':
    app.run(debug=True)