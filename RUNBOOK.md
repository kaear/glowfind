# GlowFind Runbook

## Troubleshooting

### Symptom: "No module named flask"
**Cause:** If there's no module named flask, it's probably because you have the wrong .venv turned on, or you haven't installed the packages yet.

**Solution:** In the `glowfind` folder, run the app with the project's own Python:
```bash
.venv/bin/python app.py
```
If it still doesn't work, install the packages and try again:
```bash
.venv/bin/python -m pip install -r requirements.txt
```

### Symptom: Store download says "429 Too Many Requests"
**Cause:** This happens because the stores are blocking the download due to the script sending too many requests in a short time.

**Solution:**
1. Stop the script with Control+C. The products you already have are safe.
2. Wait an hour, or a day if it happens again.
3. In `update_products.py`, put a '#' in front of the stores that already worked, so you only ask for the rest.
4. Run the script once.
5. Remove the '#' marks when you're done.

### Symptom: A store shows the wrong name
**Cause:** I put `"""` around some stores to skip them. Python doesn't treat that as a comment, it treats it as a string. So it got joined onto the name of the next store, Makeup by Mario.

**Solution:**
1. In `update_products.py`, remove the `"""` from the store list. To skip stores, use '#' instead.
2. Fix the names that were already saved:
```bash
sqlite3 glowfind.db "UPDATE products SET store = 'Makeup by Mario' WHERE url LIKE 'https://makeupbymario.com%';"
```
3. Restart the app.

### Symptom: New products don't show up in search
**Cause:** The app builds the search index once, on the first search, and then reuses it. If I update the products while the app is running, it keeps using the old index.

**Solution:**
1. Stop the app with Control+C.
2. Start it again with `.venv/bin/python app.py`.

## Maintenance

### Update the products
1. Stop the app.
2. Run `.venv/bin/python update_products.py`.
3. Start the app again.

### Run the tests
```bash
.venv/bin/python -m pytest
```