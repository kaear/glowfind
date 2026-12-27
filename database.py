import csv
import sqlite3

DB_FILE = "glowfind.db"


def connect():
    db = sqlite3.connect(DB_FILE)
    db.row_factory = sqlite3.Row  # so I can use row["title"]
    db.executescript(open("tables.sql").read())

    # first time running: load the products from the csv
    count = db.execute("SELECT COUNT(*) FROM products").fetchone()[0]
    if count == 0:
        with open("products.csv", encoding="utf-8") as file:
            for product in csv.DictReader(file):
                add_product(db, product)
        db.commit()
    return db


def add_product(db, product):
    db.execute(
        """INSERT OR REPLACE INTO products
           (store, title, product_type, price, available, image_url, url, tags)
           VALUES (:store, :title, :product_type, :price, :available, :image_url, :url, :tags)""",
        product,
    )
