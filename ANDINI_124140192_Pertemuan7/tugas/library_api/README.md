# LibraryAPI - Praktikum PAW Pertemuan 7

## Identitas

- **Nama Lengkap :** *Andini*
- **NIM :** *124140192*
- **Kelas Praktikum :** *RB*

## Deskripsi Aplikasi

Aplikasi web **LibraryAPI** merupakan aplikasi REST API sederhana berbasis Python menggunakan Pyramid Framework. Aplikasi ini digunakan untuk mengelola data perpustakaan, khususnya data kategori buku (Categories) dan data buku (Books).

Aplikasi menggunakan PostgreSQL sebagai database dan SQLAlchemy sebagai ORM untuk menghubungkan serta mengelola data. Selain itu, Marshmallow digunakan untuk melakukan validasi data sebelum diproses oleh aplikasi.

Studi kasus yang dipilih: **LibraryAPI (Sistem Pengelolaan Data Perpustakaan)**.

## Panduan Menjalankan

1. Buka folder proyek `ANDINI_124140192_Pertemuan7` menggunakan VS Code.
2. Pastikan PostgreSQL sudah aktif dan database `library_api_db` sudah tersedia.
3. Buka terminal VS Code.
4. Aktifkan virtual environment dari folder utama proyek:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

5. Masuk ke direktori aplikasi:

   ```powershell
   cd "tugas\library_api"
   ```

6. Pastikan dependensi aplikasi sudah terpasang.
7. Jalankan aplikasi menggunakan perintah:

   ```powershell
   pserve development.ini
   ```

8. Buka browser dan akses alamat berikut:

   `http://localhost:6543/`

9. Jika aplikasi berhasil dijalankan, akan muncul respons JSON dengan status `success`.

## Struktur Folder

```text
ANDINI_124140192_Pertemuan7/
│
├── .venv/
│
├── screenshots/
│   ├── 01_Hasil_Menjalankan_LibraryAPI.webp
│   ├── 02_Read_All_Categories.png
│   ├── 03_Read_Detail_Category.png
│   ├── 04_Update_Category.png
│   └── 05_Delete_Category.png
│
└── tugas/
    └── library_api/
        ├── library_api/
        │   ├── models/
        │   ├── schemas/
        │   ├── services/
        │   ├── views/
        │   ├── routes.py
        │   └── __init__.py
        │
        ├── alembic/
        ├── development.ini
        ├── setup.py
        └── README.md
```

## Daftar Fitur

- [x] Menjalankan aplikasi menggunakan Pyramid Framework.
- [x] Menghubungkan aplikasi dengan database PostgreSQL.
- [x] Pengelolaan data kategori buku (Categories).
- [x] Menampilkan seluruh kategori buku menggunakan HTTP GET.
- [x] Menampilkan detail kategori berdasarkan ID.
- [x] Memperbarui data kategori menggunakan HTTP PUT.
- [x] Menghapus data kategori menggunakan HTTP DELETE.
- [x] Menyediakan endpoint pengelolaan data buku (Books).
- [ ] Pengujian CRUD Books secara lengkap.

## Tangkapan Layar

Dokumentasi hasil pengerjaan aplikasi LibraryAPI.

| Tampilan / Kondisi | Gambar |
| ------------------ | ------ |
| Menjalankan LibraryAPI | ![LibraryAPI](../../screenshots/01_Hasil_Menjalankan_LibraryAPI.webp) |
| Read All Categories | ![Read All Categories](../../screenshots/02_Read_All_Categories.png) |
| Read Detail Category | ![Read Detail Category](../../screenshots/03_Read_Detail_Category.png) |
| Update Category | ![Update Category](../../screenshots/04_Update_Category.png) |
| Delete Category | ![Delete Category](../../screenshots/05_Delete_Category.png) |

## Penjelasan Teknis Singkat

**Pyramid Framework.** Digunakan sebagai framework utama untuk membangun REST API. Pyramid mengatur konfigurasi aplikasi, routing, dan view yang menangani permintaan dari pengguna.

**SQLAlchemy dan PostgreSQL.** SQLAlchemy digunakan sebagai ORM untuk menghubungkan aplikasi dengan database PostgreSQL. Model Category dan Book digunakan untuk merepresentasikan tabel kategori dan buku. Relasi antara keduanya menggunakan `category_id` sebagai foreign key.

**Marshmallow.** Digunakan untuk melakukan validasi data yang diterima melalui request API sebelum diproses lebih lanjut.

**Models.** Bagian models digunakan untuk mendefinisikan struktur tabel database. Model Category menyimpan informasi nama dan deskripsi kategori, sedangkan model Book menyimpan informasi judul, penulis, ISBN, harga, deskripsi, dan kategori buku.

**Services.** Bagian services berisi logika pengelolaan data, seperti mengambil seluruh data, mengambil data berdasarkan ID, menambahkan data, memperbarui data, dan menghapus data dari database.

**Views dan Routes.** Views berfungsi menangani request dan response dari pengguna, sedangkan routes digunakan untuk menentukan alamat endpoint API. Pengujian dilakukan menggunakan HTTP Method GET, POST, PUT, dan DELETE.

**Pengujian API.** Pengujian endpoint dilakukan melalui PowerShell menggunakan perintah `Invoke-RestMethod` untuk mengirim request dan melihat respons dari aplikasi.

**Database Migration.** Alembic digunakan untuk mengelola perubahan struktur database agar model aplikasi dapat disesuaikan dengan tabel pada PostgreSQL.

---

**Praktikum Pengembangan Aplikasi Web (PAW) - Pertemuan 7**