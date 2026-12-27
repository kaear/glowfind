-- count how many different visitors got to each step
SELECT 'Visited' AS step, COUNT(DISTINCT visitor) AS visitors
FROM events WHERE action = 'visit'

UNION ALL
SELECT 'Searched', COUNT(DISTINCT visitor)
FROM events WHERE action = 'search'

UNION ALL
SELECT 'Saw products', COUNT(DISTINCT visitor)
FROM events WHERE action = 'search' AND result_count > 0

UNION ALL
SELECT 'Clicked a product', COUNT(DISTINCT visitor)
FROM events WHERE action = 'click';
