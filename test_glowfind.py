import pytest

import database
from app import app
from search import build_index, search, split_words

PRODUCTS = [
    {"id": 1, "title": "Rich Cream", "product_type": "", "store": "Kosas", "tags": "oat"},
    {"id": 2, "title": "Oat Cream", "product_type": "", "store": "Kosas", "tags": ""},
    {"id": 3, "title": "Lip Gloss", "product_type": "", "store": "Kosas", "tags": ""},
]


@pytest.fixture
def client(tmp_path, monkeypatch):
    # use a separate database so tests don't change the real one
    monkeypatch.setattr(database, "DB_FILE", tmp_path / "test.db")
    return app.test_client()


def test_split_words():
    assert split_words("Crème Lip-Gloss") == ["creme", "lip", "gloss"]


def test_index():
    assert build_index(PRODUCTS)["cream"] == {1, 2}


def test_search():
    ids = [product["id"] for product in search(PRODUCTS, "oat cream")]
    assert ids == [2, 1]  # the title match is first
    assert search(PRODUCTS, "perfume") == []


def test_search_page(client):
    page = client.get("/?q=oat cream").text
    assert "Mini Oat So Simple Water Cream" in page
    assert "$12.00" in page


def test_click_goes_to_store(client):
    client.get("/")
    assert client.get("/go/1").location == "https://colourpop.com/products/rose-latte"


def test_funnel(client):
    client.get("/")
    client.get("/?q=blush")
    client.get("/?q=mascara")
    client.get("/go/1")
    db = database.connect()
    rows = db.execute(open("funnel.sql").read()).fetchall()
    db.close()
    assert [row["visitors"] for row in rows] == [1, 1, 1, 1]
    assert client.get("/dashboard").status_code == 200
    
def test_sort_low(client):
    page = client.get("/?q=mascara&sort=low").text
    assert page.index("$17.00") < page.index("$34.00")
    
def test_sort_high(client):
    page = client.get("/?q=mascara&sort=high").text
    assert page.index("$17.00") > page.index("$34.00")
    