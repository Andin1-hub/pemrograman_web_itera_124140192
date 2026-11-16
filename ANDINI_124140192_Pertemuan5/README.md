# Tugas Pertemuan 5: Sistem Manajemen Perpustakaan (Python OOP)

## Identitas

- **Nama Lengkap :** _Andini_
- **NIM :** _124140192_
- **Kelas Praktikum :** _RB_

## Deskripsi Program

Program **Sistem Manajemen Perpustakaan** sederhana berbasis Python dengan pendekatan Object-Oriented Programming (OOP). Program ini dapat menambahkan item perpustakaan berupa buku dan majalah, menampilkan katalog beserta statusnya, mencari item berdasarkan judul atau ID, serta mensimulasikan proses peminjaman dan perhitungan denda keterlambatan.

## Panduan Menjalankan

1. Clone / unduh repository ini.
2. Buka folder `andini_124140192_pertemuan5` di VS Code.
3. Pastikan Python 3.10 atau lebih baru sudah terpasang.
4. Masuk ke folder tugas, lalu jalankan program utama:

```bash
cd tugas_perpustakaan
python main.py
```

Untuk menjalankan file latihan, kembali ke folder pertemuan 5 lalu jalankan, misalnya:

```bash
python latihan/02_class_object.py
```

## Struktur Folder

```
andini_124140192_pertemuan5/
├── latihan/                       # Latihan praktikum (Hands-on 1 s.d. 7)
│   ├── 01_everything_is_object.py
│   ├── 01_procedural_vs_oop.py
│   ├── 02_class_object.py
│   ├── 03_inheritance.py
│   ├── 04_encapsulation.py
│   ├── 05_polymorphism.py
│   └── 06_abstract_class.py
│
├── tugas_perpustakaan/            # Tugas utama: Sistem Manajemen Perpustakaan
│   ├── library_item.py            # Abstract class LibraryItem, subclass Book & Magazine
│   ├── member.py                  # Class Member (data anggota)
│   ├── library.py                 # Class Library (pengelola koleksi)
│   └── main.py                    # Program utama
│
├── screenshot/
│   └── output.png                 # Bukti output program
│
├── README.md                      # Dokumentasi proyek
└── .gitignore                     # Mengabaikan __pycache__/ dan venv/
```

## Daftar Fitur

- [x] Class dan object dengan atribut serta method
- [x] Abstract class `LibraryItem` menggunakan modul `abc`
- [x] Inheritance: `Book` dan `Magazine` mewarisi `LibraryItem`
- [x] Encapsulation: `__koleksi` bersifat private, `_judul` dan `_id_item` bersifat protected
- [x] Property decorator (`@property`) untuk `id_item`, `judul`, dan `is_dipinjam`
- [x] Polymorphism: method `hitung_denda()` memiliki aturan berbeda untuk buku dan majalah
- [x] Tambah item ke perpustakaan
- [x] Menampilkan katalog beserta status ketersediaan
- [x] Mencari item berdasarkan judul (tidak case-sensitive) atau ID
- [x] Simulasi peminjaman item dan perhitungan denda keterlambatan

## Tangkapan Layar

| Tampilan / Kondisi                                                                        | Gambar                                   |
| ----------------------------------------------------------------------------------------- | ---------------------------------------- |
| Output program: katalog, pencarian judul & ID, peminjaman, dan katalog setelah peminjaman | ![Output Program](screenshot/output.png) |

## Penjelasan Teknis Singkat

**Abstract Class.** `LibraryItem` diturunkan dari `ABC` dan memiliki method abstrak `hitung_denda()` yang wajib diimplementasikan oleh setiap subclass. Dengan cara ini, setiap jenis item harus menentukan aturan dendanya sendiri, dan Python akan menolak pembuatan objek dari subclass yang belum lengkap.

**Inheritance.** `Book` dan `Magazine` mewarisi atribut dan method dari `LibraryItem`, seperti `pinjam()`, `kembalikan()`, dan properti `judul`. Dengan begitu, kode umum cukup ditulis sekali di class induk.

**Encapsulation & Property.** Atribut `__koleksi` di class `Library` dibuat private sehingga daftar koleksi hanya bisa diubah lewat method `tambah_item()`. Di `LibraryItem`, atribut `_judul` dan `_id_item` dibuat protected, lalu diakses melalui `@property`. Hal ini menjaga data tetap aman dari perubahan langsung yang tidak diinginkan.

**Polymorphism.** Fungsi `hitung_denda()` dipanggil dengan cara yang sama pada semua item, tetapi hasilnya berbeda. Buku dikenakan denda Rp 1.000 per hari, sedangkan majalah Rp 500 per hari.

**Pencarian.** Method `cari()` di class `Library` menggunakan perulangan dan kondisi `if`. Pencarian judul dilakukan dengan `.lower()` agar tidak sensitif terhadap huruf besar atau kecil, sedangkan pencarian ID dilakukan dengan membandingkan teks ID secara persis.
