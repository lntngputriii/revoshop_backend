INSERT INTO users (username, email, password, first_name, last_name) VALUES
('polcasan', 'polca.san@gmail.com', 'polca123', 'Polcasan', 'Whale'),
('benimaru', 'beni.maru@gmail.com', 'beni123', 'Benimaru', 'Red'),
('veldora', 'veldora@gmail.com', 'veldora123', 'Veldora', 'Dragon');

INSERT INTO categories (category_name, description) VALUES
('Bedroom', 'All things related to bedroom furniture and decor'),
('Garden', 'All things related to garden furniture and decor'),
('Floor and Paint', 'All things related to flooring and painting supplies');

INSERT INTO products (category_id, product_name, description, price, stock_quantity) VALUES
(1, 'Blanket', 'Warm cozy blanket', 75000, 50),
(1, 'Pillow', 'Soft comfortable pillow', 50000, 100),
(2, 'Flower Pot', 'Red flower pot', 15000, 20),
(2, 'Garden Table', 'Sturdy outdoor table', 250000, 15),
(3, 'Wooden floor', 'High-quality wooden flooring planks', 15000, 40),
(3, 'Blue Paint Set', 'Complete set of blue gradation paints', 180000, 60);

INSERT INTO orders (user_id, total_amount, order_status) VALUES
(1, 125000, 'Completed'),
(2, 15000, 'Processing'),
(3, 15000, 'Pending');

INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES
(1, 1, 1, 75000),
(1, 2, 1, 50000),
(2, 3, 1, 15000),
(3, 5, 1, 15000);