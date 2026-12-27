CREATE TABLE IF NOT EXISTS products (
  id INTEGER PRIMARY KEY,
  store TEXT,
  title TEXT,
  product_type TEXT,
  price REAL,
  available INTEGER,   -- 1 = in stock, 0 = sold out
  image_url TEXT,
  url TEXT UNIQUE,
  tags TEXT
);

-- one row every time someone visits, searches or clicks
CREATE TABLE IF NOT EXISTS events (
  id INTEGER PRIMARY KEY,
  visitor TEXT,
  action TEXT,
  keywords TEXT,
  result_count INTEGER
);
