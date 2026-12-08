
"""Modul pengelolaan daftar harga alat tani."""

from src.model.galat import DataTidakValid
from src.model.sewaan import Sewaan


class DaftarHarga:
    """Mengelola informasi harga seluruh alat yang disewakan."""

    def __init__(self, alat: list[Sewaan]) -> None:
        """Membuat daftar harga dari kumpulan alat."""
        if not alat:
            raise DataTidakValid(
                "Daftar harga tidak dapat disusun dari daftar kosong"
            )

        self._alat = list(alat)

    def biaya_semua(self, jumlah_hari: int) -> list[tuple[str, int]]:
        """Menghitung biaya sewa setiap alat."""
        return [
            (alat.nama, alat.biaya_sewa(jumlah_hari))
            for alat in self._alat
        ]

    def termurah(self, jumlah_hari: int) -> tuple[str, int]:
        """Mencari alat dengan biaya sewa paling murah."""
        return min(
            self.biaya_semua(jumlah_hari),
            key=lambda item: item[1],
        )

    def total_bila_semua_disewa(self, jumlah_hari: int) -> int:
        """Menghitung total biaya jika semua alat disewa."""
        return sum(
            biaya for _, biaya in self.biaya_semua(jumlah_hari)
        )

    def biaya_berdasarkan_kode(
        self,
        kode: str,
        jumlah_hari: int,
    ) -> tuple[str, int]:
        """Mencari biaya sewa alat berdasarkan kode."""
        for alat in self._alat:
            if alat.kode == kode:
                return (
                    alat.nama,
                    alat.biaya_sewa(jumlah_hari),
                )

        raise KeyError(kode)
