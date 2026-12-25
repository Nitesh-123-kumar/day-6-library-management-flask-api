
import pytest
from app import app, books


@pytest.fixture
def client():
    app.config["TESTING"] = True
    books.clear()

    with app.test_client() as test_client:
        yield test_client

    books.clear()


def test_home_endpoint(client):
    response = client.get("/")
    assert response.status_code == 200


def test_get_empty_books(client):
    response = client.get("/books")

    assert response.status_code == 200
    assert response.json["count"] == 0


def test_add_book_successfully(client):
    response = client.post(
        "/books",
        json={
            "title": "Python Basics",
            "author": "John",
            "year": 2025
        }
    )

    assert response.status_code == 201
    assert response.json["book"]["title"] == "Python Basics"


def test_get_book_by_id(client):
    client.post("/books", json={
        "title": "Python",
        "author": "John",
        "year": 2025
    })

    response = client.get("/books/1")

    assert response.status_code == 200
    assert response.json["book"]["id"] == 1


def test_book_not_found(client):
    response = client.get("/books/999")
    assert response.status_code == 404


# EDGE CASE 1: Empty input
def test_empty_json_body(client):
    response = client.post(
        "/books",
        data="",
        content_type="application/json"
    )

    assert response.status_code == 400


# EDGE CASE 2: Very large input
def test_very_large_input(client):
    large_data = {
        "title": "A" * 20000,
        "author": "John",
        "year": 2025
    }

    response = client.post("/books", json=large_data)

    assert response.status_code == 413


# EDGE CASE 3: Wrong data types
def test_wrong_title_type(client):
    response = client.post("/books", json={
        "title": 123,
        "author": "John",
        "year": 2025
    })

    assert response.status_code == 400


def test_wrong_author_type(client):
    response = client.post("/books", json={
        "title": "Python",
        "author": ["John"],
        "year": 2025
    })

    assert response.status_code == 400


def test_wrong_year_type(client):
    response = client.post("/books", json={
        "title": "Python",
        "author": "John",
        "year": "2025"
    })

    assert response.status_code == 400


def test_boolean_year_rejected(client):
    response = client.post("/books", json={
        "title": "Python",
        "author": "John",
        "year": True
    })

    assert response.status_code == 400


# Additional validation tests
def test_missing_field(client):
    response = client.post("/books", json={
        "title": "Python"
    })

    assert response.status_code == 400


def test_empty_title(client):
    response = client.post("/books", json={
        "title": " ",
        "author": "John",
        "year": 2025
    })

    assert response.status_code == 400


def test_invalid_json(client):
    response = client.post(
        "/books",
        data="{invalid json}",
        content_type="application/json"
    )

    assert response.status_code == 400


def test_wrong_content_type(client):
    response = client.post(
        "/books",
        data='{"title":"Python"}',
        content_type="text/plain"
    )

    assert response.status_code == 415
