# downloads the newest products from each store
import time
from urllib.robotparser import RobotFileParser

import requests

from database import add_product, connect

STORES = {
    "ColourPop": "https://colourpop.com",
    "Cocokind": "https://cocokind.com",
    "Kosas": "https://kosas.com",
    "Krave Beauty": "https://kravebeauty.com",
    "Tower 28": "https://www.tower28beauty.com",
    "Versed": "https://versedskin.com",
    "Morphe": "https://morphe.com",
    "e.l.f Cosmetics": "https://elfcosmetics.com",
    "Rare Beauty": "https://rarebeauty.com",
    "Glossier": "https://glossier.com",
    "Kylie Cosmetics": "https://kyliecosmetics.com",
    "Fenty Beauty": "https://fentybeauty.com",
    "Milk Makeup": "https://milkmakeup.com",
    "r.e.m Beauty": "https://rembeauty.com",
    "ONE/SIZE Beauty": "https://onesizebeauty.com",
    "ILIA Beauty": "https://iliabeauty.com",
    "Laura Mercier": "https://lauramercier.com",
    "Makeup by Mario": "https://makeupbymario.com",
    "tarte cosmetics": "https://tartecosmetics.com",
    "Jones Road Beauty": "https://jonesroadbeauty.com",
    "bareMinerals": "https://bareminerals.com",
    "Saie": "https://saiehello.com",
    "Haus Labs": "https://hauslabs.com",
    "Milani Cosmetics": "https://milanicosmetics.com",
    "Wet n Wild": "https://wetnwildbeauty.com",
    
}


def make_product(item, store, site):
    # keep only the parts I need, skip things with no price or photo
    price = float(item["variants"][0]["price"])
    title = item["title"].lower()
    if price == 0 or not item["images"]:
        return None
    for word in ["gift card", "gift with purchase", "one-day gift", "sample"]:
        if word in title:
            return None
    return {
        "store": store,
        "title": item["title"],
        "product_type": item["product_type"],
        "price": price,
        "available": int(item["variants"][0]["available"]),
        "image_url": item["images"][0]["src"],
        "url": site + "/products/" + item["handle"],
        "tags": " ".join(item["tags"]),
    }


def allowed(site):
    # robots.txt says which pages a program can read
    robots = RobotFileParser()
    robots.parse(requests.get(site + "/robots.txt", timeout=30).text.splitlines())
    return robots.can_fetch("*", site + "/products.json")


def download(store, site):
    products = []
    page = 1
    while True:
        time.sleep(2)  # don't send requests too fast
        response = requests.get(f"{site}/products.json?limit=250&page={page}", timeout=30)
        response.raise_for_status()
        items = response.json()["products"]
        if not items:
            return products
        for item in items:
            product = make_product(item, store, site)
            if product:
                products.append(product)
        page += 1


def main():
    db = connect()
    for store, site in STORES.items():
        try:
            if not allowed(site):
                print(store, "does not allow this, skipping")
                continue
            products = download(store, site)
        except requests.RequestException as error:
            print(store, "failed, keeping the old products:", error)
            continue
        if products:
            db.execute("DELETE FROM products WHERE store = ?", (store,))
            for product in products:
                add_product(db, product)
            db.commit()
        print(store, "-", len(products), "products")
    db.close()


if __name__ == "__main__":
    main()
