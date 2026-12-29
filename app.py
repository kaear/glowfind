import uuid

from flask import Flask, make_response, redirect, render_template, request

from database import connect
from search import build_index, search

app = Flask(__name__)
saved_index = None  # built on the first search, then reused


def save_event(db, visitor, action, keywords="", result_count=0):
    db.execute(
        "INSERT INTO events (visitor, action, keywords, result_count) VALUES (?, ?, ?, ?)",
        (visitor, action, keywords, result_count),
    )
    db.commit()


@app.route("/")
def home():
    global saved_index
    db = connect()

    # give new visitors a random id and keep it in a cookie
    visitor = request.cookies.get("visitor")
    if not visitor:
        visitor = str(uuid.uuid4())
        save_event(db, visitor, "visit")

    keywords = request.args.get("q", "").strip().lower()
    sort = request.args.get("sort", "match")
    
    results = []
    if keywords:
        products = db.execute("SELECT * FROM products").fetchall()
        
        if saved_index is None:
            saved_index = build_index(products)
        results = search(products, keywords, saved_index)
        
        def get_price(product):
            return product["price"]

        if sort == "low":
            results.sort(key=get_price)
        elif sort == "high":
            results.sort(key=get_price, reverse=True)
            
        save_event(db, visitor, "search", keywords, len(results))
    db.close()

    response = make_response(render_template("home.html", keywords=keywords, products=results, sort=sort))
    response.set_cookie("visitor", visitor)
    return response


@app.route("/go/<int:product_id>")
def go(product_id):
    # save the click, then send them to the store
    db = connect()
    product = db.execute("SELECT url FROM products WHERE id = ?", (product_id,)).fetchone()
    if product is None:
        db.close()
        return "Product not found", 404
    save_event(db, request.cookies.get("visitor"), "click")
    db.close()
    return redirect(product["url"])


@app.route("/dashboard")
def dashboard():
    db = connect()
    funnel = db.execute(open("funnel.sql").read()).fetchall()
    top_searches = db.execute(
        """SELECT keywords, COUNT(*) AS times FROM events
           WHERE action = 'search'
           GROUP BY keywords ORDER BY times DESC LIMIT 10"""
    ).fetchall()
    no_results = db.execute(
        """SELECT keywords, COUNT(*) AS times FROM events
           WHERE action = 'search' AND result_count = 0
           GROUP BY keywords ORDER BY times DESC LIMIT 10"""
    ).fetchall()
    db.close()
    return render_template("dashboard.html", funnel=funnel, top_searches=top_searches, no_results=no_results)


if __name__ == "__main__":
    app.run(port=5050)
