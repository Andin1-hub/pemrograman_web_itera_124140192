from abc import ABC, abstractmethod


class LibraryItem(ABC):
    """Kelas induk abstrak untuk semua item di perpustakaan."""

    def __init__(self, id_item, judul):
        self._id_item = id_item      # protected
        self._judul = judul          # protected
        self._dipinjam = False       # protected

    @property
    def id_item(self):
        return self._id_item

    @property
    def judul(self):
        return self._judul

    @property
    def is_dipinjam(self):
        return self._dipinjam

    def pinjam(self):
        if self._dipinjam:
            return False
        self._dipinjam = True
        return True

    def kembalikan(self):
        self._dipinjam = False

    @abstractmethod
    def hitung_denda(self, hari_telat):
        """Setiap jenis item wajib punya aturan denda sendiri."""
        pass


class Book(LibraryItem):
    """Buku: denda Rp 1.000 per hari."""

    def hitung_denda(self, hari_telat):
        return hari_telat * 1000


class Magazine(LibraryItem):
    """Majalah: denda Rp 500 per hari."""

    def hitung_denda(self, hari_telat):
        return hari_telat * 500