from flask import Flask, request, jsonify

app = Flask(__name__)

# Temporary in-memory book storage
books = []
next_id = 1


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to the Library REST API",
        "available_endpoints": [
            "GET /books",
            "POST /books"
        ]
    }), 200


# GET API - Retrieve all books
@app.route("/books", methods=["GET"])
def get_books():
    return jsonify({
        "message": "Books retrieved successfully",
        "total_books": len(books),
        "books": books
    }), 200


# POST API - Add a new book
@app.route("/books", methods=["POST"])
def add_book():
    global next_id

    if not request.is_json:
        return jsonify({
            "error": "Request must contain JSON data."
        }), 400

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Invalid JSON object."
        }), 400

    required_fields = ["title", "author"]

    for field in required_fields:
        if not isinstance(data.get(field), str) or not data[field].strip():
            return jsonify({
                "error": f"{field} is required and must be text."
            }), 400

    new_book = {
        "id": next_id,
        "title": data["title"].strip(),
        "author": data["author"].strip()
    }

    books.append(new_book)
    next_id += 1

    return jsonify({
        "message": "Book added successfully",
        "book": new_book
    }), 201


if __name__ == "__main__":
    app.run(debug=True)