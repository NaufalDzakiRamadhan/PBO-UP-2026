"""Modul kelas Perontok sebagai turunan AlatTani."""

from __future__ import annotations

from typing import Final

from src.alat_tani import AlatTani


class Perontok(AlatTani):
    """Merepresentasikan alat tani berupa mesin perontok."""

    MINIMUM_HARI_SEWA: Final[int] = 2
    JUMLAH_KOLOM_PERONTOK_CSV: Final[int] = 3

    def __init__(
        self,
        kode: str,
        nama: str,
        tarif_per_hari: int,
    ) -> None:
        """Membuat objek mesin perontok."""
        super().__init__(kode, nama, tarif_per_hari)

    @classmethod
    def dari_baris_csv(cls, baris: str) -> Perontok:
        """Membuat objek perontok dari satu baris CSV."""
        bagian = baris.strip().split(cls.PEMISAH_BARIS)

        if len(bagian) != cls.JUMLAH_KOLOM_PERONTOK_CSV:
            raise ValueError("Format data perontok tidak sesuai")

        kode, nama, tarif = bagian

        return cls(
            kode=kode.strip(),
            nama=nama.strip(),
            tarif_per_hari=int(tarif.strip()),
        )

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
            f"{super().__str__()} · "
            f"minimum sewa {self.MINIMUM_HARI_SEWA} hari"
        )
