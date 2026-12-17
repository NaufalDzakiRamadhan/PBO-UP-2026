"""Modul alat mesin perontok."""

from src.model.alat_tani import AlatTani


class Perontok(AlatTani):
    """Merepresentasikan mesin perontok hasil pertanian."""

    MINIMUM_HARI_SEWA = 2

    def __init__(
        self,
        kode: str,
        nama: str,
        tarif_per_hari: int,
    ) -> None:
        """Membuat objek mesin perontok."""
        super().__init__(kode, nama, tarif_per_hari)

    def hari_ditagih(self, jumlah_hari: int) -> int:
        """Menentukan jumlah hari yang harus dibayar."""
        return max(
            super().hari_ditagih(jumlah_hari),
            self.MINIMUM_HARI_SEWA,
        )

    def biaya_tambahan(self, _jumlah_hari: int) -> int:
        """Mengembalikan biaya tambahan mesin perontok."""
        return 0

    def syarat_pemakaian(self) -> str:
        """Mengembalikan syarat penggunaan mesin perontok."""
        return "Mesin harus digunakan sesuai petunjuk pengoperasian."
