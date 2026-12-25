
from flask import Flask, jsonify, request

app = Flask(__name__)

# Maximum request size: 16 KB
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024

# In-memory book storage
books = []

# GET: API information
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Library Management REST API",
        "status": "running",
        "endpoints": {
            "GET": "/books",
            "GET_BY_ID": "/books/<id>",
            "POST": "/books"
        }
    }), 200


# GET: Retrieve all books
@app.route("/books", methods=["GET"])
def get_books():
    return jsonify({
        "success": True,
        "count": len(books),
        "books": books
    }), 200


# GET: Retrieve a book by ID
@app.route("/books/<int:book_id>", methods=["GET"])
def get_book(book_id):
    book = next(
        (item for item in books if item["id"] == book_id),
        None
    )

    if book is None:
        return jsonify({
            "success": False,
            "error": "Book not found"
        }), 404

    return jsonify({
        "success": True,
        "book": book
    }), 200


# POST: Add a new book using raw JSON
@app.route("/books", methods=["POST"])
def add_book():

    if not request.is_json:
        return jsonify({
            "success": False,
            "error": "Content-Type must be application/json"
        }), 415

    if not request.get_data():
        return jsonify({
            "success": False,
            "error": "Request body cannot be empty"
        }), 400

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "success": False,
            "error": "JSON body must be an object"
        }), 400

    required_fields = ["title", "author", "year"]

    for field in required_fields:
        if field not in data:
            return jsonify({
                "success": False,
                "error": f"Missing required field: {field}"
            }), 400

    title = data["title"]
    author = data["author"]
    year = data["year"]

    if not isinstance(title, str) or not title.strip():
        return jsonify({
            "success": False,
            "error": "Title must be a non-empty string"
        }), 400

    if not isinstance(author, str) or not author.strip():
        return jsonify({
            "success": False,
            "error": "Author must be a non-empty string"
        }), 400

    if isinstance(year, bool) or not isinstance(year, int):
        return jsonify({
            "success": False,
            "error": "Year must be an integer"
        }), 400

    if year < 1 or year > 9999:
        return jsonify({
            "success": False,
            "error": "Year must be between 1 and 9999"
        }), 400

    new_book = {
        "id": len(books) + 1,
        "title": title.strip(),
        "author": author.strip(),
        "year": year
    }

    books.append(new_book)

    return jsonify({
        "success": True,
        "message": "Book added successfully",
        "book": new_book
    }), 201


# Handle oversized requests
@app.errorhandler(413)
def request_too_large(error):
    return jsonify({
        "success": False,
        "error": "Request too large. Maximum size is 16 KB."
    }), 413


# Handle unsupported HTTP methods
@app.errorhandler(405)
def method_not_allowed(error):
    return jsonify({
        "success": False,
        "error": "HTTP method not allowed"
    }), 405


if __name__ == "__main__":
    app.run(debug=False)
