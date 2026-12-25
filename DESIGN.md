
# Design Notes – Library Management REST API

## 1. Technology
- Python
- Flask
- Pytest
- JSON

## 2. Architecture
The application uses Flask routes to handle HTTP requests.
JSON is used for communication between the client and server.
Book records are stored in memory.

## 3. API Methods
- GET: Retrieve all books.
- GET by ID: Retrieve an individual book.
- POST: Add a new book.

## 4. Input Validation
- Empty request bodies are rejected.
- Required fields are checked.
- Title and author must be strings.
- Year must be an integer.
- Requests larger than 16 KB are rejected.
- Invalid JSON is rejected.

## 5. Error Handling
- 400: Invalid input.
- 404: Book not found.
- 405: Method not allowed.
- 413: Request too large.
- 415: Unsupported content type.

## 6. Storage Decision
In-memory storage keeps the API lightweight.
Data resets when the application restarts.

## 7. Testing
Pytest is used to test normal operations,
empty inputs, large inputs and wrong data types.
