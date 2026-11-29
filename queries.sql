
SELECT product_name, price, stock_quantity 
FROM products 
WHERE price < 110000
ORDER BY price DESC 
LIMIT 3;