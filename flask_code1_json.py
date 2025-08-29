from flask import Flask
from flask import request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome"

@app.route("/submit", methods=['GET','POST'])
def submit():
    if not request.is_json:
        return jsonify({"error": "Invalid input, JSON expected"}), 400
    data = request.get_json()
    name = data.get("name")
    if not name:
        return jsonify({"error": "Name is required"}), 400
    return jsonify({"message": f"Hello {name}"}), 200

if __name__ == "__main__":
    app.run(debug=True)

