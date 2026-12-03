
"""Modul kelas Traktor sebagai turunan AlatTani."""

from typing import Final

from src.model.alat_tani import AlatTani


class Traktor(AlatTani):
    """Merepresentasikan alat tani berupa traktor."""

    ONGKOS_OPERATOR_PER_HARI: Final[int] = 100_000

    def __init__(
        self,
        kode: str,
        nama: str,
        tarif_per_hari: int,
        tenaga_kuda: int,
    ) -> None:
        """Membuat objek traktor."""
        super().__init__(kode, nama, tarif_per_hari)

        if tenaga_kuda <= 0:
            raise ValueError("Tenaga kuda harus lebih dari nol")

        self._tenaga_kuda = tenaga_kuda

    @property
    def tenaga_kuda(self) -> int:
        """Mengembalikan kapasitas tenaga kuda traktor."""
        return self._tenaga_kuda

    def biaya_sewa(self, jumlah_hari: int) -> int:
        """Menghitung biaya sewa beserta ongkos operator."""
        biaya_dasar = super().biaya_sewa(jumlah_hari)
        biaya_operator = (
            self.ONGKOS_OPERATOR_PER_HARI * jumlah_hari
        )

        return biaya_dasar + biaya_operator

    def __str__(self) -> str:
        """Menampilkan informasi lengkap traktor."""
        return (
            f"{super().__str__()} - "
            f"{self._tenaga_kuda} HP - termasuk operator"
        )

