from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Mock product data for now
mock_products = [
    {
        "title": "Wireless Noise Cancelling Headphones",
        "price": "$129.99",
        "url": "https://www.amazon.com/example1",
        "image": "https://via.placeholder.com/150"
    },
    {
        "title": "Smart Fitness Tracker Watch",
        "price": "$49.99",
        "url": "https://www.amazon.com/example2",
        "image": "https://via.placeholder.com/150"
    },
    {
        "title": "Ergonomic Office Chair",
        "price": "$199.99",
        "url": "https://www.amazon.com/example3",
        "image": "https://via.placeholder.com/150"
    }
]

@app.route("/")
def home():
    return jsonify({"message": "AI Product Finder Backend is Running"})

@app.route("/recommend", methods=["GET"])
def recommend():
    query = request.args.get("q", "")
    if not query:
        return jsonify({"error": "Missing search query"}), 400

    filtered = [p for p in mock_products if query.lower() in p["title"].lower()]
    return jsonify(filtered if filtered else mock_products)

if __name__ == "__main__":
    app.run(debug=True)
