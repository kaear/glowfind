import re


def split_words(text):
    # "Lip Gloss Set" -> ["lip", "gloss", "set"]
    text = text.lower().replace("è", "e")
    return re.findall("[a-z0-9]+", text)


def build_index(products):
    # the index is a dictionary: word -> set of product ids that have that word
    # example: {"blush": {8, 9, 10}, "matte": {1, 8}}
    index = {}
    for product in products:
        text = product["title"] + " " + product["product_type"] + " " + product["store"] + " " + product["tags"]
        for word in split_words(text):
            if word not in index:
                index[word] = set()
            index[word].add(product["id"])
    return index


def find_ids(index, keyword):
    # startswith lets "moistur" find "moisturizer" and "lip" find "lips"
    ids = set()
    for word in index:
        if word.startswith(keyword):
            ids = ids | index[word]
    return ids


def search(products, text, index=None):
    keywords = split_words(text)
    if not keywords:
        return []

    # keep only the products that have every keyword
    if index is None:
        index = build_index(products)
    matches = find_ids(index, keywords[0])
    for keyword in keywords[1:]:
        matches = matches & find_ids(index, keyword)

    # products with the keywords in the title go first
    def title_score(product):
        title = product["title"].lower()
        return sum(1 for keyword in keywords if keyword in title)

    results = [product for product in products if product["id"] in matches]
    results.sort(key=title_score, reverse=True)
    return results
