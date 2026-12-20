# Aplikasi RESTful API Manajemen Matakuliah - Praktikum PAW Pertemuan 6

## Identitas

- **Nama Lengkap:** Andini
- **NIM:** 124140192
- **Kelas Praktikum:** RB
- **Mata Kuliah:** Pemrograman Aplikasi Web
- **Pertemuan:** 6

## Deskripsi Aplikasi

**Aplikasi Manajemen Matakuliah** merupakan aplikasi berbasis RESTful API yang dikembangkan menggunakan **Python Pyramid Framework** dan PostgreSQL. Aplikasi ini dibuat untuk mengelola data mahasiswa dan data mata kuliah melalui operasi Create, Read, Update, dan Delete (CRUD).

Aplikasi dikembangkan menggunakan Pyramid sebagai web framework, SQLAlchemy sebagai ORM (Object Relational Mapper), PostgreSQL sebagai sistem manajemen basis data, serta Alembic untuk mengelola migrasi database.

Studi kasus yang dikerjakan:

1. **Pengelolaan Data Mahasiswa** (`mymodel.py` dan `default.py`).
2. **Pengelolaan Data Matakuliah** (`matakuliah.py`).
3. **RESTful API Matakuliah** (`views/matakuliah.py`).
4. **Pengelolaan Database** (SQLAlchemy dan PostgreSQL).
5. **Migrasi Database** (Alembic).
6. **Inisialisasi Data Awal** (`initialize_db.py`).

## Panduan Menjalankan

1. Buka folder `tugas` menggunakan VS Code.
2. Pastikan Python dan PostgreSQL sudah terpasang.
3. Buka terminal VS Code.
4. Aktifkan virtual environment menggunakan perintah:

```powershell
..\latihan\venv\Scripts\Activate.ps1
```

5. Install seluruh dependency menggunakan perintah:

```bash
pip install -e ".[testing]"
```

6. Pastikan konfigurasi database pada `development.ini` sudah sesuai.

7. Jalankan migrasi database menggunakan perintah:

```bash
alembic -c development.ini upgrade head
```

8. Jalankan inisialisasi data awal menggunakan perintah:

```bash
python -m pyramid_mahasiswa.scripts.initialize_db development.ini
```

9. Jalankan aplikasi menggunakan perintah:

```bash
pserve development.ini --reload
```

10. Buka alamat lokal berikut pada browser:

```text
http://localhost:6543
```

Untuk mengakses API Matakuliah:

```text
http://localhost:6543/api/matakuliah
```

## Struktur Folder

```text
ANDINI_124140192_Pertemuan6/
│
├── latihan/
│   └── pyramid_mahasiswa/
│
├── screenshots/
│   ├── 01-get-semua-matakuliah.png
│   ├── 02-get-detail-matakuliah.png
│   ├── 03-post-matakuliah.png
│   ├── 04-put-matakuliah.png
│   ├── 05-delete-matakuliah.png
│   └── 06-validasi-input.png
│
└── tugas/
    ├── README.md
    ├── development.ini
    ├── production.ini
    ├── setup.py
    ├── .gitignore
    │
    └── pyramid_mahasiswa/
        ├── __init__.py
        ├── routes.py
        │
        ├── alembic/
        │   ├── env.py
        │   └── versions/
        │       ├── create_mahasiswa_table.py
        │       └── create_matakuliah_table.py
        │
        ├── models/
        │   ├── __init__.py
        │   ├── meta.py
        │   ├── mymodel.py
        │   └── matakuliah.py
        │
        ├── scripts/
        │   ├── __init__.py
        │   └── initialize_db.py
        │
        └── views/
            ├── __init__.py
            ├── default.py
            ├── matakuliah.py
            └── notfound.py
```

## Daftar Fitur

- [x] Membuat project menggunakan Pyramid Framework.
- [x] Menghubungkan aplikasi dengan database PostgreSQL.
- [x] Menggunakan SQLAlchemy untuk pengelolaan database.
- [x] Menggunakan Alembic untuk migrasi database.
- [x] Membuat model Mahasiswa.
- [x] Membuat model Matakuliah.
- [x] Menambahkan atribut ID, kode mata kuliah, nama mata kuliah, SKS, dan semester.
- [x] Membuat fungsi `to_dict()` untuk mengubah objek Matakuliah menjadi dictionary.
- [x] Menambahkan minimal tiga data awal Matakuliah.
- [x] Menampilkan seluruh data Matakuliah melalui endpoint GET.
- [x] Menampilkan detail Matakuliah berdasarkan ID.
- [x] Menambahkan data Matakuliah melalui endpoint POST.
- [x] Mengubah data Matakuliah melalui endpoint PUT.
- [x] Menghapus data Matakuliah melalui endpoint DELETE.
- [x] Melakukan validasi kelengkapan input.
- [x] Melakukan validasi nilai SKS dan semester agar lebih dari 0.
- [x] Menampilkan respons 404 apabila data tidak ditemukan.
- [x] Menampilkan respons 400 apabila input tidak memenuhi validasi.

## Daftar Endpoint RESTful API

| Method | Endpoint               | Fungsi                              |
| ------ | ---------------------- | ----------------------------------- |
| GET    | `/api/matakuliah`      | Menampilkan seluruh data Matakuliah |
| GET    | `/api/matakuliah/{id}` | Menampilkan detail Matakuliah       |
| POST   | `/api/matakuliah`      | Menambahkan data Matakuliah         |
| PUT    | `/api/matakuliah/{id}` | Mengubah data Matakuliah            |
| DELETE | `/api/matakuliah/{id}` | Menghapus data Matakuliah           |

## Tangkapan Layar

Bukti pengujian aplikasi disimpan dalam folder `../screenshots/`.

| Tampilan / Kondisi     | Gambar                                                              |
| ---------------------- | ------------------------------------------------------------------- |
| GET Seluruh Matakuliah | ![GET Semua Matakuliah](../screenshots/01-get-semua-matakuliah.png) |
| GET Detail Matakuliah  | ![GET Detail](../screenshots/02-get-detail-matakuliah.png)          |
| POST Tambah Matakuliah | ![POST Matakuliah](../screenshots/03-post-matakuliah.png)           |
| PUT Edit Matakuliah    | ![PUT Matakuliah](../screenshots/04-put-matakuliah.png)             |
| DELETE Matakuliah      | ![DELETE Matakuliah](../screenshots/05-delete-matakuliah.png)       |
| Validasi Input         | ![Validasi Input](../screenshots/06-validasi-input.png)             |

## Penjelasan Teknis Singkat

**1. Pengelolaan Model Database**

Pengelolaan model database dilakukan menggunakan SQLAlchemy.

- `mymodel.py` digunakan untuk mendefinisikan model Mahasiswa.
- `matakuliah.py` digunakan untuk mendefinisikan model Matakuliah.
- Setiap model memiliki atribut yang disesuaikan dengan kebutuhan pengelolaan data.
- Model Matakuliah memiliki fungsi `to_dict()` untuk mengubah data objek menjadi dictionary.

**2. Database PostgreSQL**

PostgreSQL digunakan sebagai sistem manajemen basis data untuk menyimpan informasi Mahasiswa dan Matakuliah.

- Database digunakan untuk menyimpan data secara permanen.
- SQLAlchemy digunakan untuk menghubungkan aplikasi dengan database.
- Pengaturan koneksi database dilakukan melalui `development.ini`.

**3. Migrasi Database dengan Alembic**

Alembic digunakan untuk mengelola perubahan struktur database.

- `revision --autogenerate` digunakan untuk membuat file migrasi berdasarkan perubahan model.
- `upgrade head` digunakan untuk menerapkan migrasi ke database.
- Migrasi dilakukan untuk membuat tabel Mahasiswa dan Matakuliah.

**4. Inisialisasi Data Awal**

Inisialisasi data dilakukan melalui file `initialize_db.py`.

- Menambahkan data awal Matakuliah ke database.
- Menyediakan minimal tiga data Matakuliah.
- Memeriksa kode mata kuliah agar tidak terjadi penambahan data duplikat.

**5. RESTful API**

RESTful API dikembangkan menggunakan Pyramid Framework pada file `views/matakuliah.py`.

- GET digunakan untuk mengambil data Matakuliah.
- POST digunakan untuk menambahkan data Matakuliah.
- PUT digunakan untuk memperbarui data Matakuliah.
- DELETE digunakan untuk menghapus data Matakuliah.
- Respons API disajikan dalam format JSON.

**6. Routing**

Pengaturan endpoint dilakukan pada file `routes.py`.

- Setiap endpoint didaftarkan menggunakan `config.add_route()`.
- Setiap route menggunakan metode HTTP sesuai kebutuhan.
- `config.scan()` digunakan untuk menemukan konfigurasi view pada aplikasi.

**7. Validasi Data**

Validasi diterapkan untuk memastikan data yang dimasukkan sesuai dengan ketentuan.

- Kode Matakuliah wajib diisi.
- Nama Matakuliah wajib diisi.
- SKS wajib diisi dan harus lebih dari 0.
- Semester wajib diisi dan harus lebih dari 0.
- Data yang tidak ditemukan menghasilkan respons 404.
- Input yang tidak memenuhi ketentuan menghasilkan respons 400.

## Teknologi yang Digunakan

- **Python:** bahasa pemrograman untuk mengembangkan aplikasi.
- **Pyramid Framework:** framework untuk membangun aplikasi web dan RESTful API.
- **PostgreSQL:** sistem manajemen basis data.
- **SQLAlchemy:** ORM untuk mengelola interaksi dengan database.
- **Alembic:** mengelola migrasi dan perubahan struktur database.
- **Pyramid Jinja2:** integrasi template Jinja2 dengan Pyramid.
- **PowerShell:** menjalankan perintah dan pengujian API.

## Kesimpulan

Aplikasi Manajemen Matakuliah dibuat sebagai penerapan materi praktikum PAW Pertemuan 6 mengenai Pyramid Framework dan RESTful API. Melalui aplikasi ini, konsep pengembangan aplikasi menggunakan Pyramid, pengelolaan database PostgreSQL, SQLAlchemy, migrasi Alembic, routing, serta operasi CRUD melalui RESTful API diterapkan dalam sebuah aplikasi pengelolaan data Matakuliah.
