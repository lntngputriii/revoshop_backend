

# RevoShop Backend — Database Checkpoint 1: Sistem Basis Data Relasional E-Commerce

---

## Description
Revoshop ini dibuat oleh siswa software engineering untuk menyelesaikan tugas Checkpoint ketiga RevoShop . Proyek ini dibuat untuk mengelola data pengguna, produk, kategori, dan pesanan melalui REST API.

Aplikasi ini dibangun menggunakan Flask dan PostgreSQL dengan bantuan SQLAlchemy untuk mengelola database. Fitur yang dikembangkan mencakup operasi CRUD, validasi data, penanganan error, serta pengelolaan relasi antar tabel. Flask-Migrate juga digunakan untuk mengatur perubahan struktur database.


---

## Features
Berikut fitur yang ada di Revoshop :
- **Registrasi dan login :** Pengguna dapat membuat akun dan melakukan login.
- **Pengelolaan Produk, Category, dan Pesanan** : Menambahkan, mengubah, menghapus dan melihat data produk, category dan pesanan yang ada.
- **Relasi Antar Tabel:** Menggunakan relasi many-to-many untuk menghubungkan pesanan dengan produk melalui tabel `oerder_items`.

- **Validasi Data:** : Memeriksa data yang dikirim melalui API sebelum diproses.
- **Struktur Database:** Menggunakan primary key, foreign key, dan constraint untuk menjaga relasi antar tabel.
- **Pencegahan penghapusan produk:** Mencegah agar produk tidak bisa dihapus apabila mmasih digunakan di pesanan aktif.
---

## Tech Stack
Berikut tools yang digunakan dalam proyek Revoshop :
- **Database:** 
   - PostgreSQL (SQL) : untuk menyimpan data aplikasi
   - pgAdmin 4 : untuk mengelola dan melihat database PostgreSQL
- **Tools:** 
   - Visual Studio Code : untuk menulis dan mengelola koding program
   - Git & GitHub : untuk mengelola dan menyimpan repository project Revoshop secara online
   - Flask : framework Python untuk membuat REST API
   - Python : bahasa pemograman yang digunakan
   - SQLAlchemy : library jembatan untuk menghubungkan dan mengelola database melalui python
   - Postman : untuk mengirim request dan menguji endpoint API

---

## Project Structure & Database Schema
revoshop_backend/
├── migrations/
├── postman
├── python/
│   ├── _pycache__
|   ├── __init__.py
│   ├── config.py
│   ├── models.py
│   ├── routes.py
│   └── run.py
├── screenshots/
├── sql/
│   ├── schema.sql
│   ├── seed.sql
│   └── queries.sql
├── tests/
│   ├── conftest.py
│   └── test_categories.py
|   ├── _pycache__
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
### Database Schema

RevoShop menggunakan PostgreSQL dengan nama database `revoshop_db`. Database ini memiliki lima tabel utama sebagai berikut:

1. **`users`** — Menyimpan informasi akun pengguna, seperti username, email, dan password yang sudah di-hash.
2. **`categories`** — Menyimpan daftar kategori produk.
3. **`products`** — Menyimpan informasi produk, seperti nama, harga, stok, dan kategori.
4. **`orders`** — Menyimpan data pesanan yang dibuat oleh pengguna.
5. **`order_items`** — Menyimpan detail produk dalam setiap pesanan, termasuk jumlah dan harga produk saat transaksi.

### Database Relationships

- Satu user dapat memiliki beberapa order.
- Satu category dapat memiliki beberapa product.
- Satu order dapat berisi beberapa product, dan satu product dapat masuk ke beberapa order. Hubungan ini dikelola melalui tabel `order_items`.
- Primary key dan foreign key digunakan untuk menghubungkan tabel serta menjaga hubungan antar data.

## Installation & Setup

Ikuti langkah-langkah berikut untuk menjalankan project RevoShop di komputer lokal.

### 1. Clone Repository

```bash
git clone https://github.com/lntngputriii/revoshop_backend/tree/008fe014d3ea0332d125d112bc61d4b45658c3a0
cd revoshop_backend
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Aktifkan virtual environment:

Windows:
```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Setup Environment Variables

Buat file `.env` di folder utama project dengan mengacu pada `.env.example`.

Sesuaikan konfigurasi database dan secret key dengan pengaturan lokal masing-masing.

### 5. Setup Database

Buat database PostgreSQL dengan nama `revoshop_db`, kemudian pastikan konfigurasi database pada file `.env` sudah sesuai.

### 6. Run Database Migration

Jalankan perintah berikut untuk membuat atau memperbarui tabel database:

```bash
flask --app python.run db upgrade
```

### 7. Run the Application

Jalankan aplikasi Flask menggunakan:

```bash
python -m python.run
```

Setelah aplikasi berjalan, API dapat diakses melalui:

```text
http://127.0.0.1:5000
``` 
## API Endpoints

Berikut daftar endpoint yang tersedia dalam RevoShop API:

### User & Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `/users` | Register user baru |
| POST | `/auth/login` | Login user |

### Products

| Method | Endpoint | Description |
|---|---|---|
| GET | `/products` | Menampilkan semua produk |
| GET | `/products/<id>` | Menampilkan detail produk |
| POST | `/products` | Menambahkan produk |
| PUT | `/products/<id>` | Mengubah data produk |
| DELETE | `/products/<id>` | Menghapus produk |

### Categories

| Method | Endpoint | Description |
|---|---|---|
| GET | `/categories` | Menampilkan semua kategori |
| GET | `/categories/<id>` | Menampilkan detail kategori |
| POST | `/categories` | Menambahkan kategori |
| PUT | `/categories/<id>` | Mengubah data kategori |
| DELETE | `/categories/<id>` | Menghapus kategori |

### Orders

| Method | Endpoint | Description |
|---|---|---|
| GET | `/orders` | Menampilkan semua pesanan |
| GET | `/orders/<id>` | Menampilkan detail pesanan |
| POST | `/orders` | Membuat pesanan baru |
| PUT | `/orders/<id>` | Mengubah data pesanan |
| DELETE | `/orders/<id>` | Menghapus pesanan |

Semua endpoint menggunakan format JSON untuk mengirim dan menerima data.

## Screenshots

### 1. User & Authentication

**Register User**

![Register User](screenshots/1.1USER-POST_users-Registernewuser.png)

**Login Successful**

![Login Successful](screenshots/1.2.USER-POST_auth_login-Loginsuccesful.png)

**Login with Wrong Password**

![Login Wrong Password](screenshots/1.3.USER-POST_auth_login-wrongpassword.png)

### 2. Product API

**Create Product**

![Create Product](screenshots/2.1.PRODUCT-POST_products-newproduct.png)

**Get All Products**

![Get All Products](screenshots/2.2.PRODUCT-GET_products-Listall.png)

**Get Product by ID**

![Get Product by ID](screenshots/2.3.PRODUCT-GET_productbyid.png)

**Update Product**

![Update Product](screenshots/2.4.PRODUCT-PUT_productupdate.png)

**Delete Product**

![Delete Product](screenshots/2.5.PRODUCT-DELETE_productbyid.png)

### 3. Category API

**Create Category**

![Create Category](screenshots/3.1. CATEGORY-POSTnewproduct.png)

**Get All Categories**

![Get All Categories](screenshots/3.2CATEGORYGETallcategory.png)

**Get Category by ID**

![Get Category by ID](screenshots/3.3CATEGORYGETbyid.png)

**Update Category**

![Update Category](screenshots/3.4CATEGORYPUTupdatecategory.png)

**Delete Category**

![Delete Category](screenshots/3.5CATEGORYDELETEsucces.png)

### 4. Order API

**Create Order**

![Create Order](screenshots/4.1ORDERPOSTneworder.png)

**Get All Orders**

![Get All Orders](screenshots/4.2ORDERGETallorder.png)

**Delete Order**

![Delete Order](screenshots/4.5ORDERDELETE.png)
