# GlowFind

A search engine for beauty products. Type keywords like "oat cream" to see matching products with a photo, price and link to the store.

Made with Python, Flask, SQLite and HTML/CSS.

**[See the price dashboard on Tableau](https://public.tableau.com/app/profile/karen.ear/viz/GlowFindBeautyPrices/Dashboard)**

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
- `update_products.py` downloads products from 25 beauty stores (about 6,100 products in December 2026). `products.csv` has 68 products so the app works before the first download
- Run the tests with `pytest`
- The index is built once and reused, which cut search time from about 110 ms to 1 ms with 6,100 products. Restart the app after running `update_products.py`
