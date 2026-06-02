from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/data', methods=['GET'])
def return_json():
    data = {"message": "Hello, welcome here"}
    return jsonify(data), 200

if __name__ == '__main__':
    app.run(debug=True)