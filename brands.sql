-- how many products each brand has, and its average price

SELECT store,
       COUNT(*) AS products,
       ROUND(AVG(price), 2) AS average_price
FROM products
WHERE title NOT LIKE '%bundle%'
  AND title NOT LIKE '% set'
  AND title NOT LIKE '% set %'
  AND title NOT LIKE '%blanket%'
  AND title NOT LIKE '%glasses%'
  AND product_type NOT LIKE '%bundle%'
  AND product_type NOT LIKE '%set'
GROUP BY store
ORDER BY average_price DESC;