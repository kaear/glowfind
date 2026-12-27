# GlowFind

A search engine for beauty products. Type keywords like "oat cream" to see matching products with a photo, price and link to the store.

Made with Python, Flask, SQLite and HTML/CSS.

## How to run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Then open http://localhost:5050

## How it works

- `search.py` builds an index (a dictionary of word -> product ids) and uses sets to find products that match every keyword
- Products and visitor activity are saved in SQLite
- The dashboard shows a funnel: visited -> searched -> saw products -> clicked
- - `update_products.py` downloads products from 17 beauty stores (about 4,600 products in December 2026). `products.csv` has 68 products so the app works before the first download
- Run the tests with `pytest`
