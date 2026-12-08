
"""Modul kelas Traktor sebagai turunan AlatTani."""

from typing import Final

from src.model.alat_tani import AlatTani
from src.model.galat import DataTidakValid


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
            raise DataTidakValid(
                "Tenaga kuda harus lebih dari nol"
            )

        self._tenaga_kuda = tenaga_kuda

    @property
    def tenaga_kuda(self) -> int:
        """Mengembalikan kapasitas tenaga kuda traktor."""
        return self._tenaga_kuda

    def biaya_tambahan(self, jumlah_hari: int) -> int:
        """Menghitung ongkos operator berdasarkan lama sewa."""
        return self.ONGKOS_OPERATOR_PER_HARI * jumlah_hari

    def syarat_pemakaian(self) -> str:
        """Mengembalikan syarat penggunaan traktor."""
        return "Traktor harus dioperasikan oleh operator."

    def __str__(self) -> str:
        """Menampilkan informasi lengkap traktor."""
        return (
            f"{super().__str__()} - "
            f"{self._tenaga_kuda} HP - termasuk operator"
        )
