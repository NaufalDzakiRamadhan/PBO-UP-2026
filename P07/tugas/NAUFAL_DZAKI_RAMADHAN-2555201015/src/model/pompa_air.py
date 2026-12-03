
"""Modul kelas PompaAir sebagai turunan AlatTani."""

from typing import Final

from src.model.alat_tani import AlatTani


class PompaAir(AlatTani):
    """Merepresentasikan alat tani berupa pompa air."""

    HARGA_SOLAR_PER_LITER: Final[int] = 7_000
    LITER_PER_SERATUS_DEBIT: Final[int] = 3

    def __init__(
        self,
        kode: str,
        nama: str,
        tarif_per_hari: int,
        debit: int,
    ) -> None:
        """Membuat objek pompa air."""
        super().__init__(kode, nama, tarif_per_hari)

        if debit <= 0:
            raise ValueError("Debit pompa harus lebih dari nol")

        self._debit = debit

    @property
    def debit(self) -> int:
        """Mengembalikan kapasitas debit pompa air."""
        return self._debit

    def konsumsi_solar_harian(self) -> int:
        """Menghitung kebutuhan solar per hari."""
        return (
            self._debit * self.LITER_PER_SERATUS_DEBIT
        ) // 100

    def biaya_sewa(self, jumlah_hari: int) -> int:
        """Menghitung biaya sewa ditambah biaya solar."""
        biaya_dasar = super().biaya_sewa(jumlah_hari)
        biaya_solar = (
            self.konsumsi_solar_harian()
            * self.HARGA_SOLAR_PER_LITER
            * jumlah_hari
        )
        return biaya_dasar + biaya_solar

    def __str__(self) -> str:
        """Menampilkan informasi lengkap pompa air."""
        return (
            f"{super().__str__()} - "
            f"{self._debit} liter/menit"
        )

