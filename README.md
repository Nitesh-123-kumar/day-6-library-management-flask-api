
# Day 6 – Library Management System REST API

A lightweight RESTful API built using Python and Flask.

## Features
- GET all books
- GET book by ID
- POST new books using raw JSON
- JSON input validation
- Empty input handling
- Large request protection
- Wrong data type validation
- HTTP error handling
- Automated tests using Pytest

## Technologies
- Python
- Flask
- Pytest
- REST API
- JSON

## Installation

Clone the repository:

```bash
git clone https://github.com/Nitesh-123-kumar/day-6-library-management-flask-api.git
cd day-6-library-management-flask-api
```

Create virtual environment:

```bash
python -m venv .venv
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the application

```bash
python app.py
```

Server address:

http://127.0.0.1:5000

## Run tests

```bash
pytest -v
```

## POST JSON Example

Endpoint: POST /books

Content-Type: application/json

```json
{
  "title": "Python Basics",
  "author": "John",
  "year": 2025
}
```

Expected response: HTTP 201 Created.

## GET Example

Endpoint: GET /books

Returns all available books.

## Error Handling

| Status | Description |
|---|---|
| 200 | Successful request |
| 201 | Book created |
| 400 | Invalid input |
| 404 | Book not found |
| 405 | Method not allowed |
| 413 | Request too large |
| 415 | Unsupported content type |

## Testing

Automated tests cover:
- Successful GET and POST requests
- Empty JSON body
- Very large input
- Wrong data types
- Missing fields
- Invalid JSON
- Missing books

## Storage

This beginner project uses in-memory storage.
Book records reset when the server restarts.

## Author

Nitesh Kesharwani
GitHub: https://github.com/Nitesh-123-kumar
