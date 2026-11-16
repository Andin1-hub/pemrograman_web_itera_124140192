class Member:
    """Data anggota perpustakaan."""

    def __init__(self, id_anggota, nama):
        self.id_anggota = id_anggota
        self.nama = nama

    def __str__(self):
        return f"Anggota({self.id_anggota}): {self.nama}"