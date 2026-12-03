
"""Modul kelas Perontok sebagai turunan AlatTani."""

from typing import Final

from src.model.alat_tani import AlatTani


class Perontok(AlatTani):
    """Merepresentasikan alat tani berupa mesin perontok."""

    MINIMUM_HARI_SEWA: Final[int] = 2

    def __init__(
        self,
        kode: str,
        nama: str,
        tarif_per_hari: int,
    ) -> None:
        """Membuat objek mesin perontok."""
        super().__init__(kode, nama, tarif_per_hari)

    @classmethod
    def hari_ditagih(cls, jumlah_hari: int) -> int:
        """Menentukan jumlah hari yang harus dibayar."""
        if jumlah_hari < 1:
            raise ValueError("Jumlah hari sewa minimal 1 hari")

        return max(jumlah_hari, cls.MINIMUM_HARI_SEWA)

    def biaya_sewa(self, jumlah_hari: int) -> int:
        """Menghitung biaya dengan minimum sewa dua hari."""
        hari = self.hari_ditagih(jumlah_hari)
        return super().biaya_sewa(hari)

    def __str__(self) -> str:
        """Menampilkan informasi lengkap mesin perontok."""
        return (
            f"{super().__str__()} - "
            f"minimum sewa {self.MINIMUM_HARI_SEWA} hari"
        )

