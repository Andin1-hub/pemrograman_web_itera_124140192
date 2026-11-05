# Aplikasi Manajemen Buku Pribadi - Praktikum PAW Pertemuan 3

## Identitas

- **Nama Lengkap:** Andini
- **NIM:** 124140192
- **Kelas Praktikum:** RB
- **Mata Kuliah:** Pemrograman Aplikasi Web
- **Pertemuan:** 3

## Deskripsi Aplikasi

**RuangBaca** merupakan aplikasi web sederhana untuk mengelola koleksi buku pribadi menggunakan **React JS**. Aplikasi ini dibuat untuk membantu pengguna mencatat dan mengatur buku yang dimiliki, sedang dibaca, maupun ingin dibeli.

Aplikasi dikembangkan menggunakan Vite sebagai build tool dan React sebagai library utama. Pengelolaan data dilakukan menggunakan React Hooks, Context API, serta localStorage agar data buku tetap tersimpan meskipun halaman browser dimuat ulang.

Studi kasus yang dikerjakan:
1. **Pengelolaan Data Buku** (`BookForm.jsx` dan `BookList.jsx`)
2. **Filter dan Pencarian Buku** (`BookFilter.jsx`)
3. **Statistik Koleksi Buku** (`Stats.jsx`)
4. **Penyimpanan Data** (`useLocalStorage.js`)

## Panduan Menjalankan

1. Buka folder `ANDINI_124140192_pertemuan3` menggunakan VS Code.
2. Pastikan Node.js dan npm sudah terpasang.
3. Buka terminal VS Code dengan menekan `Ctrl + ``.
4. Install seluruh dependency menggunakan perintah:

```bash
npm install
```

5. Jalankan aplikasi dengan perintah:

```bash
npm run dev
```

6. Buka alamat lokal yang muncul di terminal, biasanya:

```text
http://localhost:5173
```

Untuk menjalankan pengujian unit testing:

```bash
npm test -- --run
```

Untuk melakukan build aplikasi:

```bash
npm run build
```

## Struktur Folder

```text
ANDINI_124140192_pertemuan3/
├── public/
│
├── src/
│   ├── components/
│   │   ├── BookForm.jsx
│   │   ├── BookFilter.jsx
│   │   ├── BookList.jsx
│   │   ├── BookItem.jsx
│   │   └── BookForm.test.jsx
│   │
│   ├── context/
│   │   └── BookContext.jsx
│   │
│   ├── hooks/
│   │   ├── useLocalStorage.js
│   │   └── useBookStats.js
│   │
│   ├── pages/
│   │   ├── Home.jsx
│   │   └── Stats.jsx
│   │
│   ├── App.jsx
│   ├── main.jsx
│   ├── index.css
│   └── setupTests.js
│
├── screenshots/
│   ├── beranda.png
│   ├── tambah-buku.png
│   ├── edit-buku.png
│   ├── statistik.png
│   ├── testing.png
│   └── build.png
│
├── index.html
├── package.json
├── package-lock.json
├── vite.config.js
├── .gitignore
└── README.md
```

## Daftar Fitur

- [x] Menambahkan data buku baru.
- [x] Mengisi judul buku dan nama penulis.
- [x] Memilih status buku: Milik, Sedang Dibaca, dan Ingin Dibeli.
- [x] Mengedit informasi buku yang sudah ditambahkan.
- [x] Menghapus buku dari daftar koleksi.
- [x] Mencari buku berdasarkan judul atau nama penulis.
- [x] Memfilter buku berdasarkan status.
- [x] Menyimpan data buku menggunakan localStorage.
- [x] Mempertahankan data buku setelah halaman browser dimuat ulang.
- [x] Menampilkan statistik jumlah koleksi buku.
- [x] Navigasi halaman menggunakan React Router DOM.
- [x] Menggunakan React Context API untuk berbagi data buku.
- [x] Menggunakan custom hooks `useLocalStorage` dan `useBookStats`.
- [x] Menggunakan PropTypes untuk validasi props komponen.
- [x] Melakukan validasi input judul dan nama penulis.
- [x] Menampilkan pesan kesalahan apabila input wajib belum diisi.
- [x] Menyediakan unit testing menggunakan Vitest dan React Testing Library.

## Tangkapan Layar

| Tampilan / Kondisi | Gambar |
| ------------------ | ------ |
| Halaman Beranda dan Daftar Buku | ![Beranda](screenshots/beranda.png) |
| Form Tambah Buku | ![Tambah Buku](screenshots/tambah-buku.png) |
| Form Edit Buku | ![Edit Buku](screenshots/edit-buku.png) |
| Halaman Statistik | ![Statistik](screenshots/statistik.png) |
| Hasil Unit Testing | ![Testing](screenshots/testing.png) |
| Hasil Build Aplikasi | ![Build](screenshots/build.png) |

## Penjelasan Teknis Singkat

**1. Pengelolaan Data Buku**

Pengelolaan data buku dilakukan melalui komponen `BookForm.jsx`, `BookList.jsx`, dan `BookItem.jsx`.

- `BookForm.jsx` digunakan untuk menambahkan dan mengedit informasi buku.
- `BookList.jsx` digunakan untuk menampilkan seluruh daftar buku.
- `BookItem.jsx` digunakan untuk menampilkan informasi setiap buku beserta tombol edit dan hapus.
- Setiap buku memiliki judul, nama penulis, status, dan ID sebagai identitas data.

**2. Filter dan Pencarian Buku**

Fitur pencarian dan filter dibuat menggunakan komponen `BookFilter.jsx`.

- Pencarian dilakukan berdasarkan judul atau nama penulis.
- Filter digunakan untuk menampilkan buku berdasarkan status.
- Pengelolaan input pencarian dan filter menggunakan `useState`.
- Data yang ditampilkan disesuaikan dengan kata kunci pencarian dan status yang dipilih.

**3. Penyimpanan Data dengan localStorage**

Penyimpanan data dilakukan melalui custom hook `useLocalStorage.js`.

- `useState` digunakan untuk mengelola data buku.
- `useEffect` digunakan untuk menyimpan perubahan data ke localStorage.
- Data disimpan dalam format JSON.
- Data tetap tersedia setelah halaman browser di-refresh.

**4. Context API**

Context API diterapkan pada file `BookContext.jsx`.

- `createContext()` digunakan untuk membuat konteks data buku.
- `BookProvider` menyediakan data dan fungsi pengelolaan buku kepada komponen lain.
- `useContext()` digunakan melalui custom hook `useBooks()`.
- Fungsi yang tersedia meliputi `addBook()`, `updateBook()`, dan `deleteBook()`.

**5. Custom Hooks**

Aplikasi menggunakan dua custom hooks, yaitu:

- `useLocalStorage.js`: mengelola penyimpanan dan pengambilan data dari localStorage.
- `useBookStats.js`: menghitung jumlah seluruh buku, buku milik, buku yang sedang dibaca, dan buku yang ingin dibeli.

**6. React Router DOM**

Navigasi antarhalaman menggunakan library React Router DOM.

- Halaman Beranda (`Home.jsx`) digunakan untuk mengelola koleksi buku.
- Halaman Statistik (`Stats.jsx`) digunakan untuk menampilkan ringkasan koleksi.
- Komponen `Link`, `Routes`, dan `Route` digunakan untuk mengatur navigasi halaman.

**7. PropTypes dan Validasi Input**

PropTypes diterapkan pada komponen untuk memeriksa tipe data props yang diterima.

Validasi input diterapkan pada `BookForm.jsx` untuk memastikan judul buku dan nama penulis tidak kosong. Apabila pengguna belum mengisi data wajib, aplikasi akan menampilkan pesan kesalahan.

**8. Unit Testing**

Pengujian dilakukan menggunakan Vitest dan React Testing Library pada file `BookForm.test.jsx`.

Pengujian mencakup:
- Memastikan form tambah buku ditampilkan.
- Memastikan input judul dan penulis tersedia.
- Memastikan pesan kesalahan muncul saat form kosong.
- Memastikan fungsi `onSubmit` menerima data buku yang benar.
- Memastikan data buku ditampilkan saat mode edit.
- Memastikan tombol batal memanggil fungsi `onCancel`.

## Teknologi yang Digunakan

- **React JS:** membangun antarmuka aplikasi.
- **Vite:** menjalankan dan membangun aplikasi.
- **React Router DOM:** mengatur navigasi antarhalaman.
- **React Hooks:** mengelola state dan efek samping.
- **Context API:** berbagi data buku antar-komponen.
- **localStorage:** menyimpan data buku di browser.
- **PropTypes:** memvalidasi props komponen.
- **Vitest:** menjalankan unit testing.
- **React Testing Library:** menguji perilaku komponen.

## Kesimpulan

Aplikasi RuangBaca dibuat sebagai penerapan materi praktikum PAW Pertemuan 3 mengenai React JS. Melalui aplikasi ini, konsep functional components, React Hooks, Context API, React Router, custom hooks, PropTypes, localStorage, serta unit testing diterapkan dalam sebuah aplikasi manajemen buku pribadi.