
"""Modul pengelolaan daftar harga objek sewaan."""

from src.model.sewaan import Sewaan


class DaftarHarga:
    """Mengelola daftar harga berbagai objek yang dapat disewakan."""

    def __init__(self, alat: list[Sewaan]) -> None:
        """Membuat daftar harga dari objek yang memenuhi kontrak Sewaan."""
        if not alat:
            raise ValueError(
                "Daftar harga tidak dapat disusun dari daftar kosong"
            )

        self._alat = list(alat)

    def biaya_semua(self, jumlah_hari: int) -> list[tuple[str, int]]:
        """Menghitung biaya sewa setiap objek."""
        return [
            (alat.nama, alat.biaya_sewa(jumlah_hari))
            for alat in self._alat
        ]

    def termurah(self, jumlah_hari: int) -> Sewaan:
        """Mengembalikan objek dengan biaya sewa paling murah."""
        return min(
            self._alat,
            key=lambda alat: alat.biaya_sewa(jumlah_hari),
        )

    def total_bila_semua_disewa(self, jumlah_hari: int) -> int:
        """Menghitung total biaya sewa seluruh objek."""
        return sum(
            alat.biaya_sewa(jumlah_hari)
            for alat in self._alat
        )

    def biaya_berdasarkan_kode(
        self,
        kode: str,
        jumlah_hari: int,
    ) -> tuple[str, int]:
        """Mencari biaya sewa berdasarkan kode objek."""
        for alat in self._alat:
            if alat.kode == kode:
                return alat.nama, alat.biaya_sewa(jumlah_hari)

        raise KeyError(kode)
