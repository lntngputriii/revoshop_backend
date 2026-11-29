DROP TABLE IF EXISTS order_items CASCADE;
DROP TABLE IF EXISTS orders CASCADE;
DROP TABLE IF EXISTS products CASCADE;
DROP TABLE IF EXISTS categories CASCADE;
DROP TABLE IF EXISTS users CASCADE;
--biar ga muncul eror table already exists

--tabel user utk data akun user revoshop
CREATE TABLE users (
    user_id SERIAL PRIMARY KEY, --ngebuat id otomatis kalo ada user baru
    username VARCHAR(50) NOT NULL UNIQUE, --wajib diisi, gaboleh sama
    email VARCHAR(100) NOT NULL UNIQUE,
    password VARCHAR(10) NOT NULL,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP --catet waktu daftar user
);

-- mengkategorikan produk berdasarkan jenis
CREATE TABLE categories (
    category_id SERIAL PRIMARY KEY, -- mangkanya ini pk karna gaboleh sama/duplikat
    category_name VARCHAR(100) NOT NULL UNIQUE,
    description TEXT
);

--isinya data produk yg ada di toko revoshop
CREATE TABLE products (
    product_id SERIAL PRIMARY KEY,
    category_id INT NOT NULL,
    product_name VARCHAR(150) NOT NULL,
    description TEXT,
    price INT NOT NULL CHECK (price >= 0), --cek biar harga dan angka ga minus 0
    stock_quantity INT NOT NULL CHECK (stock_quantity >= 0),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (category_id) REFERENCES categories(category_id) ON DELETE RESTRICT --hubungin produk ke tabel categories. pake restrict biar kategorinya ga kehapus kalo ada produk yg pake kategori ini
);

--mencatat transaksi pesanan user revoshop
CREATE TABLE orders (
    order_id SERIAL PRIMARY KEY,
    user_id INT NOT NULL,
    total_amount INT NOT NULL CHECK (total_amount >= 0),
    order_status VARCHAR(50) NOT NULL ,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

--junction table, banyak hubungan, intinya detail info disini kalo ga salah
CREATE TABLE order_items (
    order_item_id SERIAL PRIMARY KEY,
    order_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL CHECK (quantity > 0),
    unit_price NUMERIC(10, 2) NOT NULL CHECK (unit_price >= 0),
    FOREIGN KEY (order_id) REFERENCES orders(order_id) ON DELETE CASCADE,
    FOREIGN KEY (product_id) REFERENCES products(product_id) ON DELETE RESTRICT
);