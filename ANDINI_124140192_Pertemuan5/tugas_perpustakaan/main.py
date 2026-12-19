from library_item import Book, Magazine
from member import Member
from library import Library


def main():
    perpus = Library()

    # 1. Tambah item
    perpus.tambah_item(Book(1, "Pemrograman Python"))
    perpus.tambah_item(Book(2, "Dasar Basis Data"))
    perpus.tambah_item(Magazine(3, "Majalah Teknologi Edisi 1"))
    perpus.tambah_item(Magazine(4, "Majalah Sains Edisi 5"))

    # 2. Tampilkan katalog
    print("=== KATALOG PERPUSTAKAAN ===")
    perpus.tampilkan_katalog()

    # 3. Cari berdasarkan judul
    print("\n=== HASIL PENCARIAN 'python' ===")
    for item in perpus.cari("python"):
        print(f"{item.id_item} | {item.judul}")

    # 4. Cari berdasarkan id
    print("\n=== HASIL PENCARIAN ID '3' ===")
    for item in perpus.cari("3"):
        print(f"{item.id_item} | {item.judul}")

    # 5. Simulasi peminjaman dan denda
    anggota = Member(1, "Andini")
    buku = perpus.cari("python")[0]
    if buku.pinjam():
        print(f"\n{anggota.nama} berhasil meminjam '{buku.judul}'")
    print("Denda jika telat 3 hari:", buku.hitung_denda(3))

    print("\n=== KATALOG SETELAH PEMINJAMAN ===")
    perpus.tampilkan_katalog()


if __name__ == "__main__":
    main()