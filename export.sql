-- products for the Tableau dashboard, without bundles, sets and non-beauty items

SELECT store, title, product_type, price, available
FROM products
WHERE title NOT LIKE '%bundle%'
  AND title NOT LIKE '% set'
  AND title NOT LIKE '% set %'
  AND title NOT LIKE '%blanket%'
  AND title NOT LIKE '%glasses%'
  AND product_type NOT LIKE '%bundle%'
  AND product_type NOT LIKE '%set';