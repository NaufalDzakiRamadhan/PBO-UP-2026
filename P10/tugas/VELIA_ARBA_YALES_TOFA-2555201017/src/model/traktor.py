from __future__ import annotations

from typing import Final

from src.model.alat_tani import AlatTani
from src.model.galat import BarisPendataanRusak, DataTidakValid

JUMLAH_KOLOM_CSV: Final[int] = 4


class Traktor(AlatTani):
    """Traktor roda dua. Wajib dioperasikan petugas UPJA."""

    ONGKOS_OPERATOR_HARIAN: Final[int] = 100_000

    def __init__(
        self, kode: str, nama: str, tarif_harian: int, tenaga_kuda: int
    ) -> None:
        super().__init__(kode, nama, tarif_harian)

        if tenaga_kuda <= 0:
            raise DataTidakValid(
                f"tenaga kuda harus lebih dari nol, diterima {tenaga_kuda}"
            )

        self._tenaga_kuda = tenaga_kuda

    @property
    def tenaga_kuda(self) -> int:
        return self._tenaga_kuda

    @classmethod
    def from_baris_csv(cls, baris: str) -> Traktor:
        bagian = [nilai.strip() for nilai in baris.split(",")]

        if len(bagian) != JUMLAH_KOLOM_CSV:
            raise BarisPendataanRusak(
                "Baris CSV Traktor harus memiliki 4 kolom"
            )

        kode, nama, tarif, tenaga_kuda = bagian
        try:
            return cls(kode, nama, int(tarif), int(tenaga_kuda))
        except ValueError as penyebab:
            raise BarisPendataanRusak(
                "Data angka pada baris CSV Traktor tidak sah"
            ) from penyebab

    def biaya_tambahan(self, jumlah_hari: int) -> int:
        return self.ONGKOS_OPERATOR_HARIAN * jumlah_hari

    def syarat_pemakaian(self) -> str:
        return "Wajib menggunakan operator dari petugas UPJA."
