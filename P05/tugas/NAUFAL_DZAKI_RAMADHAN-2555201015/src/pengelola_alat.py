
"""Modul untuk mengelola kumpulan alat tani."""

from src.alat_tani import AlatTani


class PengelolaAlat:
    """Mengelola daftar alat tani yang terdaftar."""

    PEMISAH_LAPORAN: str = "=" * 40

    def __init__(self) -> None:
        """Membuat daftar alat kosong."""
        self._daftar_alat: list[AlatTani] = []

    @property
    def daftar_alat(self) -> tuple[AlatTani, ...]:
        """Mengembalikan daftar alat dalam bentuk tuple."""
        return tuple(self._daftar_alat)

    def tambah_alat(self, alat: AlatTani) -> None:
        """Menambahkan alat ke daftar pengelolaan."""
        self._daftar_alat.append(alat)

    def jumlah_alat(self) -> int:
        """Mengembalikan jumlah alat dalam daftar."""
        return len(self._daftar_alat)

    def tampilkan_semua(self) -> str:
        """Menampilkan seluruh alat yang dikelola."""
        if not self._daftar_alat:
            return "Belum ada alat yang terdaftar."

        daftar = [str(alat) for alat in self._daftar_alat]
        return "\n".join(daftar)
