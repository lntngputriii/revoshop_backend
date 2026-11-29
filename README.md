

# RevoShop Backend — Database Checkpoint 1: Sistem Basis Data Relasional E-Commerce

---

## Description
Repositori ini dibuat oleh siswa software engineering untuk menyelesaikan tugas Checkpoint pertama RevoShop (Minggu 3 dan 4). Proyek ini bertujuan untuk membangun dan memahami perancangan basis data relasional menggunakan PostgreSQL, membuat schema diagram ERD, serta mengelola dokumentasi repositori GitHub untuk kebutuhan backend e-commerce.

---

## Features
- **Skema Basis Data Relasional:** Mengelola 5 tabel utama (`users`, `categories`, `products`, `orders`, `order_items`) yang saling terhubung.
- **Integritas Data Relasional:** Menerapkan aturan *Foreign Key Constraints* (`ON DELETE CASCADE` dan `ON DELETE RESTRICT`) agar data tetap aman dan konsisten.
- **Standar Mata Uang Rupiah:** Kolom harga dan transaksi menggunakan tipe data bilangan bulat (`INT`) menggunakan format Rupiah (IDR).
- **Kueri Pengujian Data:** Menyediakan skrip query SQL untuk penyaringan (`WHERE`), pengurutan (`ORDER BY`), dan pembatasan baris (`LIMIT`).

---

## Tech Stack
- **Database:** PostgreSQL (SQL)
- **Tools:** pgAdmin 4, Visual Studio Code, Git & GitHub

---

## Project Structure & Database Schema

### Struktur Berkas
- `schema.sql` — Berisi perintah DDL untuk membuat tabel database.
- `seed.sql` — Berisi data awal untuk mengisi tabel.
- `queries.sql` — Berisi kumpulan query SQL untuk pengujian data (filter, sorting, dan limit).

### Skema Basis Data (`revoshop_db`)
1. **`users`** — Menyimpan data akun user/pengguna dengan kolom `password` (`VARCHAR(10)`).
2. **`categories`** — Daftar kategori produk.
3. **`products`** — Katalog produk lengkap dengan harga dalam format Rupiah (Integer) dan stok di gudang.
4. **`orders`** — berisi informasi transaksi pesanan user/pengguna beserta total harga.
5. **`order_items`** — Tabel relasi (*junction table*) untuk merinci produk apa saja yang dibeli pada setiap transaksi.

**Aturan Relasi:**
- Menggunakan `ON DELETE CASCADE` pada relasi pesanan agar data turunan ikut terhapus secara bersih jika data utamanya dihapus.
- Menggunakan `ON DELETE RESTRICT` pada kategori dan produk untuk mencegah penghapusan data yang masih terikat dengan transaksi aktif.

---

## Installation
Berikut langkah-langkah untuk menjalankan proyek ini di komputer:

1. **Clone repositori ini ke komputer :**
   ```bash
   git clone (https://github.com/lntngputriii/revoshop_backend.git)
   cd revoshop-backend
   ```

2. **Buat database baru di PostgreSQL / pgAdmin 4:**
   Buka pgAdmin 4 atau terminal PostgreSQL, kemdian buat database dengan nama:
   ```sql
   CREATE DATABASE revoshop_db;
   ```

3. **Eksekusi Berkas Skrip SQL:**
   Buka **Query Tool** pada database `revoshop_db` yang baru saja dibuat, lalu jalankan file skrip secara berurutan dari visual code ke query pgadmin4:
   - **Langkah Pertama (`schema.sql`):** Copy dan Run isi file `schema.sql` untuk membuat struktur semua tabel database.
   - **Langkah Kedua (`seed.sql`):** Copy dan Run isi file `seed.sql` untuk memasukkan data sampel.
   

---

## Usage
Setelah memasukkan semua data sql, kita bisa mencoba untuk berinteraksi dengan database melalui pgAdmin4 untuk melakukan pengelolaan data dan pengujian kueri.

### Contoh Kueri Utama (`queries.sql`)
Menyaring produk di bawah harga Rp110.000, diurutkan dari harga tertinggi, dengan batasan 2 baris hasil:

```sql
SELECT product_name, price, stock_quantity 
FROM products 
WHERE price < 110000 
ORDER BY price DESC 
LIMIT 2;
```

---

## Screenshots
- **ERD Diagram:**
![alt text](erd-diagram.png.png)

- **Query Output:**
  ![alt text](query-output.png.png)
---
