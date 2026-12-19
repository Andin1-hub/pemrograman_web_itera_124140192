class Library:
    """Menyimpan dan mengelola koleksi item perpustakaan."""

    def __init__(self):
        self.__koleksi = []   # private: tidak bisa diakses langsung dari luar

    def tambah_item(self, item):
        self.__koleksi.append(item)

    def tampilkan_katalog(self):
        if not self.__koleksi:
            print("Katalog masih kosong.")
            return
        for item in self.__koleksi:
            status = "Dipinjam" if item.is_dipinjam else "Tersedia"
            print(f"{item.id_item} | {item.judul} | {status}")

    def cari(self, keyword):
        """Cari berdasarkan judul (mengandung kata) atau id (harus sama persis)."""
        hasil = []
        for item in self.__koleksi:
            if keyword.lower() in item.judul.lower() or keyword == str(item.id_item):
                hasil.append(item)
        return hasil