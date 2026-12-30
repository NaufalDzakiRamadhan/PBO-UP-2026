from __future__ import annotations

from typing import Final

from src.model.alat_tani import AlatTani
from src.model.galat import BarisPendataanRusak, DataTidakValid, HariTidakValid

JUMLAH_KOLOM_CSV: Final[int] = 4


class Perontok(AlatTani):
    """Mesin perontok padi. Memiliki minimum masa sewa dua hari."""

    MINIMUM_HARI_SEWA: Final[int] = 2

    def __init__(
        self, kode: str, nama: str, tarif_harian: int, kapasitas: int
    ) -> None:
        super().__init__(kode, nama, tarif_harian)

        if kapasitas <= 0:
            raise DataTidakValid(
                f"kapasitas harus lebih dari nol, diterima {kapasitas}"
            )

        self._kapasitas = kapasitas

    @property
    def kapasitas(self) -> int:
        return self._kapasitas

    @classmethod
    def from_baris_csv(cls, baris: str) -> Perontok:
        bagian = [nilai.strip() for nilai in baris.split(",")]

        if len(bagian) != JUMLAH_KOLOM_CSV:
            raise BarisPendataanRusak(
                "Baris CSV Perontok harus memiliki 4 kolom"
            )

        kode, nama, tarif, kapasitas = bagian
        try:
            return cls(kode, nama, int(tarif), int(kapasitas))
        except ValueError as penyebab:
            raise BarisPendataanRusak(
                "Data angka pada baris CSV Perontok tidak sah"
            ) from penyebab

    def hari_ditagih(self, jumlah_hari: int) -> int:
        """Menentukan jumlah hari yang benar-benar ditagihkan."""
        if jumlah_hari <= 0:
            raise HariTidakValid("Jumlah hari harus lebih dari nol")

        return max(jumlah_hari, self.MINIMUM_HARI_SEWA)

    def biaya_tambahan(self, jumlah_hari: int) -> int:
        """Perontok tidak memiliki biaya tambahan."""
        del jumlah_hari
        return 0

    def syarat_pemakaian(self) -> str:
        return "Minimum masa penyewaan adalah dua hari."
